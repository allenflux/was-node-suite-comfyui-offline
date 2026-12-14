# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Remove Background (Alpha)](#node-111) | `Image Remove Background (Alpha)` | 4 / 0 | `IMAGE` |
| [Image Remove Color](#node-112) | `Image Remove Color` | 8 / 0 | `IMAGE` |
| [Image Seamless Texture](#node-113) | `Image Seamless Texture` | 4 / 0 | `IMAGE` |
| [Image Select Channel](#node-114) | `Image Select Channel` | 2 / 0 | `IMAGE` |
| [Image Select Color](#node-115) | `Image Select Color` | 5 / 0 | `IMAGE` |
| [Image Threshold](#node-116) | `Image Threshold` | 2 / 0 | `IMAGE` |
| [Image Tiled](#node-117) | `Image Tiled` | 2 / 0 | `IMAGE` |
| [Image Displacement Warp](#node-118) | `Image Displacement Warp` | 3 / 0 | `IMAGE` |
| [Image Flip](#node-119) | `Image Flip` | 2 / 0 | `IMAGE` |
| [Image Padding](#node-120) | `Image Padding` | 7 / 0 | `IMAGE` |

<a name="node-111"></a>

### Image Remove Background (Alpha)

工作流标识 `Image Remove Background (Alpha)`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Remove Background (Alpha)"]
    A["images · IMAGE<br/>mode · COMBO<br/>threshold · INT<br/>threshold_tolerance · INT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `background` / `foreground` |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 必填 | `threshold_tolerance` | `INT` | 1 ～ 24 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-112"></a>

### Image Remove Color

工作流标识 `Image Remove Color`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Remove Color"]
    A["image · IMAGE<br/>target_red · INT<br/>target_green · INT<br/>target_blue · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `target_red` | `INT` | 0 ～ 255 |
| 必填 | `target_green` | `INT` | 0 ～ 255 |
| 必填 | `target_blue` | `INT` | 0 ～ 255 |
| 必填 | `replace_red` | `INT` | 0 ～ 255 |
| 必填 | `replace_green` | `INT` | 0 ～ 255 |
| 必填 | `replace_blue` | `INT` | 0 ～ 255 |
| 必填 | `clip_threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-113"></a>

### Image Seamless Texture

工作流标识 `Image Seamless Texture`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Seamless Texture"]
    A["images · IMAGE<br/>blending · FLOAT<br/>tiled · COMBO<br/>tiles · INT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `tiled` | `COMBO` | 下拉选项 |
| 必填 | `tiles` | `INT` | 2 ～ 6 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-114"></a>

### Image Select Channel

工作流标识 `Image Select Channel`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Select Channel"]
    A["image · IMAGE<br/>channel · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-115"></a>

### Image Select Color

工作流标识 `Image Select Color`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Select Color"]
    A["image · IMAGE<br/>red · INT<br/>green · INT<br/>blue · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `red` | `INT` | 0.0 ～ 255.0 |
| 必填 | `green` | `INT` | 0.0 ～ 255.0 |
| 必填 | `blue` | `INT` | 0.0 ～ 255.0 |
| 必填 | `variance` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-116"></a>

### Image Threshold

工作流标识 `Image Threshold`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Threshold"]
    A["image · IMAGE<br/>threshold · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-117"></a>

### Image Tiled

工作流标识 `Image Tiled`　·　菜单 `WAS Suite/Image/Process`

```mermaid
flowchart LR
    N["Image Tiled"]
    A["image · IMAGE<br/>num_tiles · INT"] -->|必填| N
    N -->|输出| Z["IMAGES · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `num_tiles` | `INT` | 2 ～ 64 |
| 输出 1 | `IMAGES` | `IMAGE` | 图像批次 |

<a name="node-118"></a>

### Image Displacement Warp

工作流标识 `Image Displacement Warp`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Displacement Warp"]
    A["images · IMAGE<br/>displacement_maps · IMAGE<br/>amplitude · FLOAT"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `displacement_maps` | `IMAGE` | 图像批次 |
| 必填 | `amplitude` | `FLOAT` | -4096 ～ 4096 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-119"></a>

### Image Flip

工作流标识 `Image Flip`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Flip"]
    A["images · IMAGE<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `horizontal` / `vertical` |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-120"></a>

### Image Padding

工作流标识 `Image Padding`　·　菜单 `WAS Suite/Image/Transform`

```mermaid
flowchart LR
    N["Image Padding"]
    A["image · IMAGE<br/>feathering · INT<br/>feather_second_pass · COMBO<br/>left_padding · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `feathering` | `INT` | 0 ～ 2048 |
| 必填 | `feather_second_pass` | `COMBO` | 下拉选项 |
| 必填 | `left_padding` | `INT` | 8 ～ 48000 |
| 必填 | `right_padding` | `INT` | 8 ～ 48000 |
| 必填 | `top_padding` | `INT` | 8 ～ 48000 |
| 必填 | `bottom_padding` | `INT` | 8 ～ 48000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
