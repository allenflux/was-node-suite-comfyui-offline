# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Bounded Image Blend with Mask](#node-41) | `Bounded Image Blend with Mask` | 6 / 0 | `IMAGE` |
| [Bounded Image Crop](#node-42) | `Bounded Image Crop` | 2 / 0 | `IMAGE` |
| [Bounded Image Crop with Mask](#node-43) | `Bounded Image Crop with Mask` | 6 / 1 | `IMAGE` · `IMAGE_BOUNDS` |
| [Image Bounds](#node-44) | `Image Bounds` | 1 / 0 | `IMAGE_BOUNDS` |
| [Inset Image Bounds](#node-45) | `Inset Image Bounds` | 5 / 0 | `IMAGE_BOUNDS` |
| [Image Bloom Filter](#node-46) | `Image Bloom Filter` | 3 / 0 | `IMAGE` |
| [Image Canny Filter](#node-47) | `Image Canny Filter` | 4 / 0 | `IMAGE` |
| [Image Chromatic Aberration](#node-48) | `Image Chromatic Aberration` | 6 / 0 | `IMAGE` |
| [Image Dragan Photography Filter](#node-49) | `Image Dragan Photography Filter` | 9 / 0 | `IMAGE` |
| [Image Edge Detection Filter](#node-50) | `Image Edge Detection Filter` | 2 / 0 | `IMAGE` |

<a name="node-41"></a>

### Bounded Image Blend with Mask

工作流标识 `Bounded Image Blend with Mask`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Bounded Image Blend with Mask"]
    A["target · IMAGE<br/>target_mask · MASK<br/>target_bounds · IMAGE_BOUNDS<br/>source · IMAGE<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `IMAGE` | 图像批次 |
| 必填 | `target_mask` | `MASK` | 遮罩 |
| 必填 | `target_bounds` | `IMAGE_BOUNDS` | — |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `blend_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `feathering` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-42"></a>

### Bounded Image Crop

工作流标识 `Bounded Image Crop`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Bounded Image Crop"]
    A["image · IMAGE<br/>image_bounds · IMAGE_BOUNDS"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `image_bounds` | `IMAGE_BOUNDS` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-43"></a>

### Bounded Image Crop with Mask

工作流标识 `Bounded Image Crop with Mask`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Bounded Image Crop with Mask"]
    A["image · IMAGE<br/>mask · MASK<br/>padding_left · INT<br/>padding_right · INT<br/>另有 2 项"] -->|必填| N
    B["return_list · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>IMAGE_BOUNDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `padding_left` | `INT` | 整数 |
| 必填 | `padding_right` | `INT` | 整数 |
| 必填 | `padding_top` | `INT` | 整数 |
| 必填 | `padding_bottom` | `INT` | 整数 |
| 可选 | `return_list` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-44"></a>

### Image Bounds

工作流标识 `Image Bounds`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Image Bounds"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE_BOUNDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-45"></a>

### Inset Image Bounds

工作流标识 `Inset Image Bounds`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Inset Image Bounds"]
    A["image_bounds · IMAGE_BOUNDS<br/>inset_left · INT<br/>inset_right · INT<br/>inset_top · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE_BOUNDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_bounds` | `IMAGE_BOUNDS` | — |
| 必填 | `inset_left` | `INT` | 整数 |
| 必填 | `inset_right` | `INT` | 整数 |
| 必填 | `inset_top` | `INT` | 整数 |
| 必填 | `inset_bottom` | `INT` | 整数 |
| 输出 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-46"></a>

### Image Bloom Filter

工作流标识 `Image Bloom Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Bloom Filter"]
    A["image · IMAGE<br/>radius · FLOAT<br/>intensity · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `radius` | `FLOAT` | 0.0 ～ 1024 |
| 必填 | `intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-47"></a>

### Image Canny Filter

工作流标识 `Image Canny Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Canny Filter"]
    A["images · IMAGE<br/>enable_threshold · COMBO<br/>threshold_low · FLOAT<br/>threshold_high · FLOAT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `enable_threshold` | `COMBO` | 下拉选项 |
| 必填 | `threshold_low` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `threshold_high` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-48"></a>

### Image Chromatic Aberration

工作流标识 `Image Chromatic Aberration`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Chromatic Aberration"]
    A["image · IMAGE<br/>red_offset · INT<br/>green_offset · INT<br/>blue_offset · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `red_offset` | `INT` | -255 ～ 255 |
| 必填 | `green_offset` | `INT` | -255 ～ 255 |
| 必填 | `blue_offset` | `INT` | -255 ～ 255 |
| 必填 | `intensity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fade_radius` | `INT` | 0 ～ 1024 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-49"></a>

### Image Dragan Photography Filter

工作流标识 `Image Dragan Photography Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Dragan Photography Filter"]
    A["image · IMAGE<br/>saturation · FLOAT<br/>contrast · FLOAT<br/>brightness · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `sharpness` | `FLOAT` | 0.0 ～ 6.0 |
| 必填 | `highpass_radius` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `highpass_samples` | `INT` | 0 ～ 6.0 |
| 必填 | `highpass_strength` | `FLOAT` | 0.0 ～ 3.0 |
| 必填 | `colorize` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-50"></a>

### Image Edge Detection Filter

工作流标识 `Image Edge Detection Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Edge Detection Filter"]
    A["image · IMAGE<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `normal` / `laplacian` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
