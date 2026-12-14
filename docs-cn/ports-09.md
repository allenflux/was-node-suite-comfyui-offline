# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Mask Dominant Region](#node-81) | `Mask Dominant Region` | 2 / 0 | `MASK` |
| [Mask Erode Region](#node-82) | `Mask Erode Region` | 2 / 0 | `MASK` |
| [Mask Fill Holes](#node-83) | `Mask Fill Holes` | 1 / 0 | `MASK` |
| [Mask Floor Region](#node-84) | `Mask Floor Region` | 1 / 0 | `MASK` |
| [Mask Gaussian Region](#node-85) | `Mask Gaussian Region` | 2 / 0 | `MASK` |
| [Mask Invert](#node-86) | `Mask Invert` | 1 / 0 | `MASK` |
| [Mask Minority Region](#node-87) | `Mask Minority Region` | 2 / 0 | `MASK` |
| [Mask Paste Region](#node-88) | `Mask Paste Region` | 5 / 0 | `MASK` |
| [Mask Rect Area](#node-89) | `Mask Rect Area` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](#node-90) | `Mask Rect Area (Advanced)` | 7 / 0 | `MASK` |

<a name="node-81"></a>

### Mask Dominant Region

工作流标识 `Mask Dominant Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Dominant Region"]
    A["masks · MASK<br/>threshold · INT"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-82"></a>

### Mask Erode Region

工作流标识 `Mask Erode Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Erode Region"]
    A["masks · MASK<br/>iterations · INT"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `iterations` | `INT` | 1 ～ 64 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-83"></a>

### Mask Fill Holes

工作流标识 `Mask Fill Holes`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Fill Holes"]
    A["masks · MASK"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-84"></a>

### Mask Floor Region

工作流标识 `Mask Floor Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Floor Region"]
    A["masks · MASK"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-85"></a>

### Mask Gaussian Region

工作流标识 `Mask Gaussian Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Gaussian Region"]
    A["masks · MASK<br/>radius · FLOAT"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `radius` | `FLOAT` | 0.0 ～ 1024 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-86"></a>

### Mask Invert

工作流标识 `Mask Invert`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Invert"]
    A["masks · MASK"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-87"></a>

### Mask Minority Region

工作流标识 `Mask Minority Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Minority Region"]
    A["masks · MASK<br/>threshold · INT"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-88"></a>

### Mask Paste Region

工作流标识 `Mask Paste Region`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Paste Region"]
    A["mask · MASK<br/>crop_mask · MASK<br/>crop_data · CROP_DATA<br/>crop_blending · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["RESULT_MASK · MASK<br/>CROP_MASK · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `crop_mask` | `MASK` | 遮罩 |
| 必填 | `crop_data` | `CROP_DATA` | — |
| 必填 | `crop_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_sharpening` | `INT` | 0 ～ 3 |
| 输出 1 | `RESULT_MASK` | `MASK` | 遮罩 |
| 输出 2 | `CROP_MASK` | `MASK` | 遮罩 |

<a name="node-89"></a>

### Mask Rect Area

工作流标识 `Mask Rect Area`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Rect Area"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 100 |
| 必填 | `y` | `INT` | 0 ～ 100 |
| 必填 | `width` | `INT` | 0 ～ 100 |
| 必填 | `height` | `INT` | 0 ～ 100 |
| 必填 | `blur_radius` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-90"></a>

### Mask Rect Area (Advanced)

工作流标识 `Mask Rect Area (Advanced)`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["Mask Rect Area (Advanced)"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MASKS · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 4096 |
| 必填 | `y` | `INT` | 0 ～ 4096 |
| 必填 | `width` | `INT` | 0 ～ 4096 |
| 必填 | `height` | `INT` | 0 ～ 4096 |
| 必填 | `image_width` | `INT` | 64 ～ 4096 |
| 必填 | `image_height` | `INT` | 64 ～ 4096 |
| 必填 | `blur_radius` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
