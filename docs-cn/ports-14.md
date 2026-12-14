# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [BLIP Model Loader](#node-131) | `BLIP Model Loader` | 3 / 0 | `BLIP_MODEL` |
| [Checkpoint Loader (Simple)](#node-132) | `Checkpoint Loader (Simple)` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [CLIPSeg Model Loader](#node-133) | `CLIPSeg Model Loader` | 1 / 0 | `CLIPSEG_MODEL` |
| [Load Lora](#node-134) | `Load Lora` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [Lora Loader](#node-135) | `Lora Loader` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [MiDaS Model Loader](#node-136) | `MiDaS Model Loader` | 1 / 0 | `MIDAS_MODEL` |
| [unCLIP Checkpoint Loader](#node-137) | `unCLIP Checkpoint Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Upscale Model Loader](#node-138) | `Upscale Model Loader` | 1 / 0 | `UPSCALE_MODEL` · `STRING` |
| [Checkpoint Loader](#node-139) | `Checkpoint Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Hub Model Down-Loader](#node-140) | `Diffusers Hub Model Down-Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |

<a name="node-131"></a>

### BLIP Model Loader

工作流标识 `BLIP Model Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["BLIP Model Loader"]
    A["blip_model · STRING<br/>vqa_model_id · STRING<br/>device · COMBO"] -->|必填| N
    N -->|输出| Z["BLIP_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blip_model` | `STRING` | 文本 |
| 必填 | `vqa_model_id` | `STRING` | 文本 |
| 必填 | `device` | `COMBO` | `cuda` / `cpu` |
| 输出 1 | `BLIP_MODEL` | `BLIP_MODEL` | — |

<a name="node-132"></a>

### Checkpoint Loader (Simple)

工作流标识 `Checkpoint Loader (Simple)`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["Checkpoint Loader (Simple)"]
    A["ckpt_name · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |
| 输出 4 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-133"></a>

### CLIPSeg Model Loader

工作流标识 `CLIPSeg Model Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["CLIPSeg Model Loader"]
    A["model · STRING"] -->|必填| N
    N -->|输出| Z["clipseg_model · CLIPSEG_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `STRING` | 文本 |
| 输出 1 | `clipseg_model` | `CLIPSEG_MODEL` | — |

<a name="node-134"></a>

### Load Lora

工作流标识 `Load Lora`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["Load Lora"]
    A["model · MODEL<br/>clip · CLIP<br/>lora_name · COMBO<br/>strength_model · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength_model` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `strength_clip` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-135"></a>

### Lora Loader

工作流标识 `Lora Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["Lora Loader"]
    A["model · MODEL<br/>clip · CLIP<br/>lora_name · COMBO<br/>strength_model · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `strength_model` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `strength_clip` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-136"></a>

### MiDaS Model Loader

工作流标识 `MiDaS Model Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["MiDaS Model Loader"]
    A["midas_model · COMBO"] -->|必填| N
    N -->|输出| Z["midas_model · MIDAS_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `midas_model` | `COMBO` | 下拉选项 |
| 输出 1 | `midas_model` | `MIDAS_MODEL` | — |

<a name="node-137"></a>

### unCLIP Checkpoint Loader

工作流标识 `unCLIP Checkpoint Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["unCLIP Checkpoint Loader"]
    A["ckpt_name · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE<br/>CLIP_VISION<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |
| 输出 4 | `CLIP_VISION` | `CLIP_VISION` | — |
| 输出 5 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-138"></a>

### Upscale Model Loader

工作流标识 `Upscale Model Loader`　·　菜单 `WAS Suite/Loaders`

```mermaid
flowchart LR
    N["Upscale Model Loader"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["UPSCALE_MODEL<br/>MODEL_NAME_TEXT · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |
| 输出 2 | `MODEL_NAME_TEXT` | `STRING` | 文本 |

<a name="node-139"></a>

### Checkpoint Loader

工作流标识 `Checkpoint Loader`　·　菜单 `WAS Suite/Loaders/Advanced`

```mermaid
flowchart LR
    N["Checkpoint Loader"]
    A["config_name · COMBO<br/>ckpt_name · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `config_name` | `COMBO` | 下拉选项 |
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |
| 输出 4 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-140"></a>

### Diffusers Hub Model Down-Loader

工作流标识 `Diffusers Hub Model Down-Loader`　·　菜单 `WAS Suite/Loaders/Advanced`

```mermaid
flowchart LR
    N["Diffusers Hub Model Down-Loader"]
    A["repo_id · STRING<br/>revision · STRING"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `repo_id` | `STRING` | 文本 |
| 必填 | `revision` | `STRING` | 文本 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |
| 输出 4 | `NAME_STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
