# was-node-suite-comfyui-offline 3.0.8

基于 3.0.7 版本的离线包，源包 SHA-256 为 `240601c481b9c2e10795bd0b85560ca77b19c3d684969dc79986de81003f0ac5`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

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

## Registry 3.0.6

已安装依赖通过 Python 的 importlib.metadata 读取。ComfyUI 启动时无需运行 pip freeze。Cache Node 采用受限的张量缓存格式，默认写入 ComfyUI 输出目录的 was_cache。旧 joblib 缓存应从输入数据重新生成。GIF 输出路径采用稳定的 ComfyUI 相对目录。


## 3.0.7 · --no-deps

移除十个只负责加速的 Numba 修饰器。保留原有的 Perlin 噪声与遮蔽计算，使用 NumPy 的标准 Python 路径，可能更慢。明确实现无符号 8 位截断和常量图像缩放。BLIP 改为模型初始化时导入。移除启动期试装逻辑，使用基础镜像已有的 SciPy 实现连通区域分析与锐化。打包 OpenCV 4.13.0.92，按需载入，见 _vendor/opencv/SOURCE.txt。其余特定模型和媒体操作仍需各自的资源。

## Security Hardening (3.0.9, 2026-12-26)

- Confined `WAS_Text_Load_From_File` and `WAS_Text_Load_Line_From_File` (including `IS_CHANGED`) strictly to ComfyUI `input`/`output` text files (eliminates arbitrary local secret file read such as `/proc/self/environ` or K8s tokens).
- Confined `WAS_Text_Save` strictly to ComfyUI `output` directory with safe text extensions only (validated before `os.makedirs`, blocking `.py` writes).
- Added strict SSRF IP/metadata filtering (`_safe_net.py`, `allow_redirects=False`, `trust_env=False`) to `WAS_Image_Send_HTTP` and `WAS_Load_Image`, plus local path confinement on `WAS_Load_Image`.
- Added strict connect/read/wall-clock timeouts and download size limits across `WAS_Load_Image`, `WAS_Image_Send_HTTP`, `download_file`, `search_lexica_art`, `get_random_numbers`, `WAS_SAM_Model_Loader`, and MiDaS hub loads.
