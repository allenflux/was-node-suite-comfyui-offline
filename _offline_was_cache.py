"""File boundaries for the WAS cache and GIF nodes."""
from pathlib import Path
from tempfile import NamedTemporaryFile
from uuid import uuid4
from zipfile import is_zipfile

import folder_paths
import torch


def output_subdirectory(value):
    root = Path(folder_paths.get_output_directory()).resolve()
    candidate = (root / (value or ".")).resolve()
    if not candidate.is_relative_to(root):
        raise ValueError(f"[WAS] output_path 必须在 ComfyUI 输出目录 {root} 下。")
    return candidate


def single_filename(text):
    if not text or text in {".", ".."} or Path(text).name != text or "\\" in text:
        raise ValueError("[WAS] 文件名只能包含名称，不能包含目录。")
    return text


def cache_payload(value):
    if isinstance(value, torch.Tensor):
        return value.detach().to("cpu")
    if value is None or type(value) in (str, int, float, bool):
        return value
    if type(value) is dict and all(type(key) in (str, int, float, bool) for key in value):
        return {key: cache_payload(item) for key, item in value.items()}
    if type(value) in (list, tuple):
        return type(value)(cache_payload(item) for item in value)
    raise ValueError("[WAS Cache] 缓存仅接受张量和基本容器。请先移除不可缓存的自定义对象或直接重新计算该分支。")


def save_cache(output, suffix, kind, value):
    name = f"{uuid4().hex}_cache" if not suffix or suffix == "auto" else single_filename(suffix)
    filename = f"{name}.{kind}"
    destination = output / filename
    temporary = None
    try:
        with NamedTemporaryFile(dir=output, prefix=".was-cache-", delete=False) as stream:
            temporary = Path(stream.name)
            torch.save({"format": "WAS Node Suite tensor cache 1", "value": cache_payload(value)}, stream)
        temporary.replace(destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return filename


def read_cache(value):
    if not value:
        return None
    roots = [Path(resolve()).resolve() for resolve in (
        folder_paths.get_output_directory, folder_paths.get_input_directory, folder_paths.get_temp_directory,
    )]
    configured = Path(value)
    choices = [configured] if configured.is_absolute() else [roots[0] / "was_cache" / configured, roots[0] / configured]
    for choice in choices:
        path = choice.resolve()
        if not path.is_file() or not any(path.is_relative_to(root) for root in roots):
            continue
        try:
            if is_zipfile(path):
                record = torch.load(path, map_location="cpu", weights_only=True)
                if type(record) is dict and record.get("format") == "WAS Node Suite tensor cache 1" and "value" in record:
                    return record["value"]
        except (OSError, RuntimeError, ValueError, EOFError, TypeError) as error:
            raise ValueError("[WAS Cache] 无法读取张量缓存，请重新执行 Cache Node 生成文件。") from error
        raise ValueError("[WAS Cache] 旧 joblib 缓存格式已停用，请重新执行 Cache Node 生成张量缓存。")
    raise FileNotFoundError(f"[WAS Cache] 找不到 {configured.name!r}。请将缓存放入 ComfyUI 输入、输出或临时目录。")
