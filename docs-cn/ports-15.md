# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Diffusers Model Loader](#node-141) | `Diffusers Model Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Boolean To Text](#node-142) | `Boolean To Text` | 1 / 0 | `STRING` |
| [CLIP Input Switch](#node-143) | `CLIP Input Switch` | 3 / 0 | `CLIP` |
| [CLIP Vision Input Switch](#node-144) | `CLIP Vision Input Switch` | 3 / 0 | `CLIP_VISION` |
| [Conditioning Input Switch](#node-145) | `Conditioning Input Switch` | 3 / 0 | `CONDITIONING` |
| [Control Net Model Input Switch](#node-146) | `Control Net Model Input Switch` | 3 / 0 | `CONTROL_NET` |
| [Image Aspect Ratio](#node-147) | `Image Aspect Ratio` | 0 / 3 | `NUMBER` · `FLOAT` · `STRING` |
| [Image Input Switch](#node-148) | `Image Input Switch` | 3 / 0 | `IMAGE` |
| [Latent Input Switch](#node-149) | `Latent Input Switch` | 3 / 0 | `LATENT` |
| [Logic Boolean](#node-150) | `Logic Boolean` | 1 / 0 | `BOOLEAN` · `NUMBER` · `INT` … |

<a name="node-141"></a>

### Diffusers Model Loader

工作流标识 `Diffusers Model Loader`　·　菜单 `WAS Suite/Loaders/Advanced`

```mermaid
flowchart LR
    N["Diffusers Model Loader"]
    A["model_path · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE<br/>NAME_STRING · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_path` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |
| 输出 4 | `NAME_STRING` | `STRING` | 文本 |

<a name="node-142"></a>

### Boolean To Text

工作流标识 `Boolean To Text`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Boolean To Text"]
    A["boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-143"></a>

### CLIP Input Switch

工作流标识 `CLIP Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["CLIP Input Switch"]
    A["clip_a · CLIP<br/>clip_b · CLIP<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_a` | `CLIP` | 文本编码器 |
| 必填 | `clip_b` | `CLIP` | 文本编码器 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-144"></a>

### CLIP Vision Input Switch

工作流标识 `CLIP Vision Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["CLIP Vision Input Switch"]
    A["clip_vision_a · CLIP_VISION<br/>clip_vision_b · CLIP_VISION<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["CLIP_VISION"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision_a` | `CLIP_VISION` | — |
| 必填 | `clip_vision_b` | `CLIP_VISION` | — |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `CLIP_VISION` | `CLIP_VISION` | — |

<a name="node-145"></a>

### Conditioning Input Switch

工作流标识 `Conditioning Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Conditioning Input Switch"]
    A["conditioning_a · CONDITIONING<br/>conditioning_b · CONDITIONING<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_a` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_b` | `CONDITIONING` | 条件数据 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-146"></a>

### Control Net Model Input Switch

工作流标识 `Control Net Model Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Control Net Model Input Switch"]
    A["control_net_a · CONTROL_NET<br/>control_net_b · CONTROL_NET<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["CONTROL_NET"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `control_net_a` | `CONTROL_NET` | 控制网络 |
| 必填 | `control_net_b` | `CONTROL_NET` | 控制网络 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-147"></a>

### Image Aspect Ratio

工作流标识 `Image Aspect Ratio`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Image Aspect Ratio"]
    B["image · IMAGE<br/>width · NUMBER<br/>height · NUMBER"] -->|可选| N
    N -->|输出| Z["aspect_number · NUMBER<br/>aspect_float · FLOAT<br/>is_landscape_bool · NUMBER<br/>aspect_ratio_common · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `width` | `NUMBER` | — |
| 可选 | `height` | `NUMBER` | — |
| 输出 1 | `aspect_number` | `NUMBER` | — |
| 输出 2 | `aspect_float` | `FLOAT` | 浮点数 |
| 输出 3 | `is_landscape_bool` | `NUMBER` | — |
| 输出 4 | `aspect_ratio_common` | `STRING` | 文本 |
| 输出 5 | `aspect_type` | `STRING` | 文本 |

<a name="node-148"></a>

### Image Input Switch

工作流标识 `Image Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Image Input Switch"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-149"></a>

### Latent Input Switch

工作流标识 `Latent Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Latent Input Switch"]
    A["latent_a · LATENT<br/>latent_b · LATENT<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_a` | `LATENT` | 潜空间样本 |
| 必填 | `latent_b` | `LATENT` | 潜空间样本 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-150"></a>

### Logic Boolean

工作流标识 `Logic Boolean`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Logic Boolean"]
    A["boolean · FLOAT"] -->|必填| N
    N -->|输出| Z["BOOLEAN<br/>NUMBER<br/>INT<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |
| 输出 2 | `NUMBER` | `NUMBER` | — |
| 输出 3 | `INT` | `INT` | 整数 |
| 输出 4 | `FLOAT` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
