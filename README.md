# WAS Node Suite

简体中文 · [English](README.en.md)

## 简介

覆盖图像描述、文本处理、语义分割、局部裁剪和潜空间混合。

**主要功能**

- 用 BLIP 生成图像描述或回答图片相关问题
- 用 CLIPSeg 按文字描述生成蒙版
- 可逐边调整裁剪范围和留白

<details>
<summary>常用参数的可选值</summary>

- [BLIP Analyze Image](docs-cn/ports-20.md#node-199) · `mode`  
  `caption` · `interrogate`

</details>

<a name="catalog"></a>

[查看全部 220 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>按关键词分割并裁剪主体</summary>

先从图像生成描述，再挑出代表目标物体的关键词，让分割模型据此生成遮罩。沿遮罩边界裁出局部后，可继续做精修或合成。

相关节点　[BLIP Analyze Image](docs-cn/ports-20.md#node-199) · [CLIPSeg Masking](docs-cn/ports-07.md#node-70) · [Bounded Image Crop with Mask](docs-cn/ports-05.md#node-43)

![按关键词分割并裁剪主体](docs-cn/art/workflow.svg)

![BLIP Analyze Image 接线图](docs-cn/art/node-199.svg)

</details>

<details>
<summary>转换 HSL 色值</summary>

将 `hsl(120, 100%, 50%)` 转换为十六进制 RGB 色值。

示例节点　[HSL to Hex](docs-cn/ports-22.md#node-219)

![转换 HSL 色值](docs-cn/art/node-219.svg)

</details>

## ComfyUI 工作流

[转换 HSL 色值 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/131-hsl-to-hex.json)

预览文本应包含 `#00FF00`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install was-node-suite-comfyui-offline@3.0.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `CLIPSeg Masking`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# was-node-suite-comfyui-offline

Offline-ready, memory-guarded repackaging of [was-node-suite-comfyui](https://github.com/ltdrdata/was-node-suite-comfyui) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`76` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `3` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `14` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
