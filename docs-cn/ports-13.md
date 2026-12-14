# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Resize](#node-121) | `Image Resize` | 7 / 0 | `IMAGE` |
| [Image Rotate](#node-122) | `Image Rotate` | 4 / 0 | `IMAGE` |
| [Image Stitch](#node-123) | `Image Stitch` | 4 / 0 | `IMAGE` |
| [Image Transpose](#node-124) | `Image Transpose` | 8 / 0 | `IMAGE` |
| [Integer place counter](#node-125) | `Integer place counter` | 1 / 0 | `INT` |
| [Blend Latents](#node-126) | `Blend Latents` | 4 / 0 | `LATENT` |
| [Latent Batch](#node-127) | `Latent Batch` | 0 / 4 | `LATENT` |
| [Latent Noise Injection](#node-128) | `Latent Noise Injection` | 2 / 0 | `LATENT` |
| [Latent Upscale by Factor (WAS)](#node-129) | `Latent Upscale by Factor (WAS)` | 4 / 0 | `LATENT` |
| [Tensor Batch to Image](#node-130) | `Tensor Batch to Image` | 2 / 0 | `IMAGE` |

<a name="node-121"></a>

### Image Resize

工作流标识 `Image Resize`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Resize"]
    A["image · IMAGE<br/>mode · COMBO<br/>supersample · COMBO<br/>resampling · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `rescale` / `resize` |
| 必填 | `supersample` | `COMBO` | 下拉选项 |
| 必填 | `resampling` | `COMBO` | 下拉选项 |
| 必填 | `rescale_factor` | `FLOAT` | 0.01 ～ 16.0 |
| 必填 | `resize_width` | `INT` | 1 ～ 48000 |
| 必填 | `resize_height` | `INT` | 1 ～ 48000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-122"></a>

### Image Rotate

工作流标识 `Image Rotate`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Rotate"]
    A["images · IMAGE<br/>mode · COMBO<br/>rotation · INT<br/>sampler · COMBO"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `transpose` / `internal` |
| 必填 | `rotation` | `INT` | 0 ～ 360 |
| 必填 | `sampler` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-123"></a>

### Image Stitch

工作流标识 `Image Stitch`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Stitch"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>stitch · COMBO<br/>feathering · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `stitch` | `COMBO` | 下拉选项 |
| 必填 | `feathering` | `INT` | 0 ～ 2048 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-124"></a>

### Image Transpose

工作流标识 `Image Transpose`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Transpose"]
    A["image · IMAGE<br/>image_overlay · IMAGE<br/>width · INT<br/>height · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `image_overlay` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | -48000 ～ 48000 |
| 必填 | `height` | `INT` | -48000 ～ 48000 |
| 必填 | `X` | `INT` | -48000 ～ 48000 |
| 必填 | `Y` | `INT` | -48000 ～ 48000 |
| 必填 | `rotation` | `INT` | -360 ～ 360 |
| 必填 | `feathering` | `INT` | 0 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-125"></a>

### Integer place counter

工作流标识 `Integer place counter`　·　菜单 `WAS Suite/Integer`

```mermaid
flowchart LR
    N["Integer place counter"]
    A["int_input · INT"] -->|必填| N
    N -->|输出| Z["INT_PLACES · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `int_input` | `INT` | 0 ～ 10000000 |
| 输出 1 | `INT_PLACES` | `INT` | 整数 |

<a name="node-126"></a>

### Blend Latents

工作流标识 `Blend Latents`　·　菜单 `WAS Suite/Latent`

```mermaid
flowchart LR
    N["Blend Latents"]
    A["latent_a · LATENT<br/>latent_b · LATENT<br/>operation · COMBO<br/>blend · FLOAT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_a` | `LATENT` | 潜空间样本 |
| 必填 | `latent_b` | `LATENT` | 潜空间样本 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 必填 | `blend` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-127"></a>

### Latent Batch

工作流标识 `Latent Batch`　·　菜单 `WAS Suite/Latent`

```mermaid
flowchart LR
    N["Latent Batch"]
    B["latent_a · LATENT<br/>latent_b · LATENT<br/>latent_c · LATENT<br/>latent_d · LATENT"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `latent_a` | `LATENT` | 潜空间样本 |
| 可选 | `latent_b` | `LATENT` | 潜空间样本 |
| 可选 | `latent_c` | `LATENT` | 潜空间样本 |
| 可选 | `latent_d` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-128"></a>

### Latent Noise Injection

工作流标识 `Latent Noise Injection`　·　菜单 `WAS Suite/Latent/Generate`

```mermaid
flowchart LR
    N["Latent Noise Injection"]
    A["samples · LATENT<br/>noise_std · FLOAT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `noise_std` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-129"></a>

### Latent Upscale by Factor (WAS)

工作流标识 `Latent Upscale by Factor (WAS)`　·　菜单 `WAS Suite/Latent/Transform`

```mermaid
flowchart LR
    N["Latent Upscale by Factor (WAS)"]
    A["samples · LATENT<br/>mode · COMBO<br/>factor · FLOAT<br/>align · COMBO"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `mode` | `COMBO` | `area` / `bicubic` / `bilinear` / `nearest` |
| 必填 | `factor` | `FLOAT` | 0.1 ～ 8.0 |
| 必填 | `align` | `COMBO` | 下拉选项 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-130"></a>

### Tensor Batch to Image

工作流标识 `Tensor Batch to Image`　·　菜单 `WAS Suite/Latent/Transform`

```mermaid
flowchart LR
    N["Tensor Batch to Image"]
    A["images_batch · IMAGE<br/>batch_image_number · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_batch` | `IMAGE` | 图像批次 |
| 必填 | `batch_image_number` | `INT` | 0 ～ 64 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
