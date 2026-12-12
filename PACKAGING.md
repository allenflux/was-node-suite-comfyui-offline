# Packaging & Hardening Summary — `was-node-suite-comfyui-offline`

| Field | Value |
| --- | --- |
| Package Name | `was-node-suite-comfyui-offline` |
| Version | `3.0.3` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/ltdrdata/was-node-suite-comfyui` (`unknown`) |
| Python Files Modified | `2` / `28` |
| OOM Preflight Call Sites Guarded | `76` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `14` |
| Runtime `pip` Calls Neutralized | `3` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `3` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `3.0.3`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
