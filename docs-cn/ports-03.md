# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Load Image Batch](#node-21) | `Load Image Batch` | 7 / 1 | `IMAGE` · `STRING` |
| [Load Text File](#node-22) | `Load Text File` | 2 / 0 | `STRING` · `DICT` |
| [Save Text File](#node-23) | `Save Text File` | 5 / 3 | 执行终点 |
| [Image Batch](#node-24) | `Image Batch` | 0 / 4 | `IMAGE` |
| [Image Blank](#node-25) | `Image Blank` | 5 / 0 | `IMAGE` |
| [Image Blend](#node-26) | `Image Blend` | 3 / 0 | `IMAGE` |
| [Image Blend by Mask](#node-27) | `Image Blend by Mask` | 4 / 0 | `IMAGE` |
| [Image Blending Mode](#node-28) | `Image Blending Mode` | 4 / 0 | `IMAGE` |
| [Images to Linear](#node-29) | `Images to Linear` | 1 / 0 | `IMAGE` |
| [Images to RGB](#node-30) | `Images to RGB` | 1 / 0 | `IMAGE` |

<a name="node-21"></a>

### Load Image Batch

工作流标识 `Load Image Batch`　·　菜单 `WAS Suite/IO`

```mermaid
flowchart LR
    N["Load Image Batch"]
    A["mode · COMBO<br/>seed · INT<br/>index · INT<br/>label · STRING<br/>另有 3 项"] -->|必填| N
    B["filename_text_extension · COMBO"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `single_image` / `incremental_image` / `random` |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `index` | `INT` | 0 ～ 150000 |
| 必填 | `label` | `STRING` | 文本 |
| 必填 | `path` | `STRING` | 文本 |
| 必填 | `pattern` | `STRING` | 文本 |
| 必填 | `allow_RGBA_output` | `COMBO` | 下拉选项 |
| 可选 | `filename_text_extension` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `filename_text` | `STRING` | 文本 |

<a name="node-22"></a>

### Load Text File

工作流标识 `Load Text File`　·　菜单 `WAS Suite/IO`

```mermaid
flowchart LR
    N["Load Text File"]
    A["file_path · STRING<br/>dictionary_name · STRING"] -->|必填| N
    N -->|输出| Z["STRING<br/>DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 必填 | `dictionary_name` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |
| 输出 2 | `DICT` | `DICT` | — |

<a name="node-23"></a>

### Save Text File

工作流标识 `Save Text File`　·　菜单 `WAS Suite/IO`

```mermaid
flowchart LR
    N["Save Text File"]
    A["text · STRING<br/>path · STRING<br/>filename_prefix · STRING<br/>filename_delimiter · STRING<br/>另有 1 项"] -->|必填| N
    B["file_extension · STRING<br/>encoding · STRING<br/>filename_suffix · STRING"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `path` | `STRING` | 文本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `filename_delimiter` | `STRING` | 文本 |
| 必填 | `filename_number_padding` | `INT` | 0 ～ 9 |
| 可选 | `file_extension` | `STRING` | 文本 |
| 可选 | `encoding` | `STRING` | 文本 |
| 可选 | `filename_suffix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-24"></a>

### Image Batch

工作流标识 `Image Batch`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Image Batch"]
    B["images_a · IMAGE<br/>images_b · IMAGE<br/>images_c · IMAGE<br/>images_d · IMAGE"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `images_a` | `IMAGE` | 图像批次 |
| 可选 | `images_b` | `IMAGE` | 图像批次 |
| 可选 | `images_c` | `IMAGE` | 图像批次 |
| 可选 | `images_d` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-25"></a>

### Image Blank

工作流标识 `Image Blank`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Image Blank"]
    A["width · INT<br/>height · INT<br/>red · INT<br/>green · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 8 ～ 4096 |
| 必填 | `height` | `INT` | 8 ～ 4096 |
| 必填 | `red` | `INT` | 0 ～ 255 |
| 必填 | `green` | `INT` | 0 ～ 255 |
| 必填 | `blue` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-26"></a>

### Image Blend

工作流标识 `Image Blend`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Image Blend"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>blend_percentage · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `blend_percentage` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### Image Blend by Mask

工作流标识 `Image Blend by Mask`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Image Blend by Mask"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>mask · IMAGE<br/>blend_percentage · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `IMAGE` | 图像批次 |
| 必填 | `blend_percentage` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### Image Blending Mode

工作流标识 `Image Blending Mode`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Image Blending Mode"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>mode · COMBO<br/>blend_percentage · FLOAT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `blend_percentage` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### Images to Linear

工作流标识 `Images to Linear`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Images to Linear"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-30"></a>

### Images to RGB

工作流标识 `Images to RGB`　·　菜单 `WAS Suite/Image`

```mermaid
flowchart LR
    N["Images to RGB"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
