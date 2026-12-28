"""Path confinement helpers for WAS Node Suite file I/O nodes."""

from __future__ import annotations

from pathlib import Path
import folder_paths

TEXT_READ_EXTS = frozenset({".txt", ".md", ".json", ".csv", ".tsv", ".log", ".srt", ".vtt", ".yaml", ".yml", ".caption"})
TEXT_WRITE_EXTS = frozenset({".txt", ".md", ".json", ".csv", ".log", ".srt", ".vtt", ".caption"})
IMAGE_EXTS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff"})


def resolve_was_read_path(raw_path: str, *, allow_exts: frozenset[str] | None = None, include_temp: bool = False) -> Path:
    text = str(raw_path or "").strip()
    if not text:
        raise ValueError("Path must not be empty.")
    roots = [
        Path(folder_paths.get_input_directory()).resolve(),
        Path(folder_paths.get_output_directory()).resolve(),
    ]
    if include_temp:
        roots.append(Path(folder_paths.get_temp_directory()).resolve())
    cand = Path(text)
    if cand.is_absolute():
        resolved = cand.resolve()
        if not any(resolved.is_relative_to(r) for r in roots):
            raise ValueError("WAS file read path must stay inside ComfyUI input/output directories.")
    else:
        resolved = None
        for r in roots:
            c = (r / cand).resolve()
            if c.is_relative_to(r) and c.is_file():
                resolved = c
                break
        if resolved is None:
            resolved = (roots[0] / cand).resolve()
            if not any(resolved.is_relative_to(r) for r in roots):
                raise ValueError("WAS file read path must stay inside ComfyUI input/output directories.")
    if allow_exts and resolved.suffix.lower() not in allow_exts:
        raise ValueError(f"Disallowed file extension for WAS read: {resolved.suffix}")
    return resolved


def resolve_was_write_dir(raw_dir: str) -> Path:
    out_root = Path(folder_paths.get_output_directory()).resolve()
    text = str(raw_dir or "").strip()
    if not text or text in (".", "./ComfyUI/output"):
        return out_root
    # Strip legacy ./ComfyUI/output prefix when relative
    norm = text.replace("\\", "/")
    if norm.startswith("./ComfyUI/output/"):
        text = norm[len("./ComfyUI/output/"):]
    elif norm.startswith("ComfyUI/output/"):
        text = norm[len("ComfyUI/output/"):]
    cand = Path(text)
    resolved = (cand if cand.is_absolute() else (out_root / cand)).resolve()
    if not resolved.is_relative_to(out_root):
        raise ValueError("WAS text write path must stay strictly inside ComfyUI output directory.")
    return resolved


def validate_was_write_ext(ext: str) -> str:
    clean = str(ext or ".txt").strip().lower()
    if clean and not clean.startswith("."):
        clean = "." + clean
    if clean not in TEXT_WRITE_EXTS:
        raise ValueError(f"Disallowed file_extension for WAS_Text_Save: {ext!r}")
    return clean
