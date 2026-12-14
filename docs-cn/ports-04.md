# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Rembg (Remove Background)](#node-31) | `Image Rembg (Remove Background)` | 10 / 0 | `IMAGE` |
| [MiDaS Depth Approximation](#node-32) | `MiDaS Depth Approximation` | 4 / 1 | `IMAGE` |
| [MiDaS Mask Image](#node-33) | `MiDaS Mask Image` | 12 / 0 | `IMAGE` |
| [Image Levels Adjustment](#node-34) | `Image Levels Adjustment` | 4 / 0 | `IMAGE` |
| [Image Rotate Hue](#node-35) | `Image Rotate Hue` | 2 / 0 | `IMAGE` |
| [Image Shadows and Highlights](#node-36) | `Image Shadows and Highlights` | 8 / 0 | `IMAGE` |
| [Image Analyze](#node-37) | `Image Analyze` | 2 / 0 | `IMAGE` |
| [Image Color Palette](#node-38) | `Image Color Palette` | 3 / 0 | `IMAGE` · `LIST` |
| [Image to Seed](#node-39) | `Image to Seed` | 1 / 0 | `INT` |
| [Bounded Image Blend](#node-40) | `Bounded Image Blend` | 5 / 0 | `IMAGE` |

<a name="node-31"></a>

### Image Rembg (Remove Background)

工作流标识 `Image Rembg (Remove Background)`　·　菜单 `WAS Suite/Image/AI`

```mermaid
flowchart LR
    N["Image Rembg (Remove Background)"]
    A["images · IMAGE<br/>transparency · BOOLEAN<br/>model · COMBO<br/>post_processing · BOOLEAN<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `transparency` | `BOOLEAN` | 布尔值 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `post_processing` | `BOOLEAN` | 布尔值 |
| 必填 | `only_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `alpha_matting` | `BOOLEAN` | 布尔值 |
| 必填 | `alpha_matting_foreground_threshold` | `INT` | 0 ～ 255 |
| 必填 | `alpha_matting_background_threshold` | `INT` | 0 ～ 255 |
| 必填 | `alpha_matting_erode_size` | `INT` | 0 ～ 255 |
| 必填 | `background_color` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### MiDaS Depth Approximation

工作流标识 `MiDaS Depth Approximation`　·　菜单 `WAS Suite/Image/AI`

```mermaid
flowchart LR
    N["MiDaS Depth Approximation"]
    A["image · IMAGE<br/>use_cpu · COMBO<br/>midas_type · COMBO<br/>invert_depth · COMBO"] -->|必填| N
    B["midas_model · MIDAS_MODEL"] -->|可选| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `use_cpu` | `COMBO` | 下拉选项 |
| 必填 | `midas_type` | `COMBO` | 下拉选项 |
| 必填 | `invert_depth` | `COMBO` | 下拉选项 |
| 可选 | `midas_model` | `MIDAS_MODEL` | — |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### MiDaS Mask Image

工作流标识 `MiDaS Mask Image`　·　菜单 `WAS Suite/Image/AI`

```mermaid
flowchart LR
    N["MiDaS Mask Image"]
    A["image · IMAGE<br/>use_cpu · COMBO<br/>midas_model · COMBO<br/>remove · COMBO<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["RESULT · IMAGE<br/>DEPTH · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `use_cpu` | `COMBO` | 下拉选项 |
| 必填 | `midas_model` | `COMBO` | 下拉选项 |
| 必填 | `remove` | `COMBO` | 下拉选项 |
| 必填 | `threshold` | `COMBO` | 下拉选项 |
| 必填 | `threshold_low` | `FLOAT` | 0 ～ 255 |
| 必填 | `threshold_mid` | `FLOAT` | 0 ～ 255 |
| 必填 | `threshold_high` | `FLOAT` | 0 ～ 255 |
| 必填 | `smoothing` | `FLOAT` | 0.0 ～ 16.0 |
| 必填 | `background_red` | `INT` | 0 ～ 255 |
| 必填 | `background_green` | `INT` | 0 ～ 255 |
| 必填 | `background_blue` | `INT` | 0 ～ 255 |
| 输出 1 | `RESULT` | `IMAGE` | 图像批次 |
| 输出 2 | `DEPTH` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### Image Levels Adjustment

工作流标识 `Image Levels Adjustment`　·　菜单 `WAS Suite/Image/Adjustment`

```mermaid
flowchart LR
    N["Image Levels Adjustment"]
    A["image · IMAGE<br/>black_level · FLOAT<br/>mid_level · FLOAT<br/>white_level · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `black_level` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `mid_level` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `white_level` | `FLOAT` | 0.0 ～ 255.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### Image Rotate Hue

工作流标识 `Image Rotate Hue`　·　菜单 `WAS Suite/Image/Adjustment`

```mermaid
flowchart LR
    N["Image Rotate Hue"]
    A["image · IMAGE<br/>hue_shift · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `hue_shift` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-36"></a>

### Image Shadows and Highlights

工作流标识 `Image Shadows and Highlights`　·　菜单 `WAS Suite/Image/Adjustment`

```mermaid
flowchart LR
    N["Image Shadows and Highlights"]
    A["image · IMAGE<br/>shadow_threshold · FLOAT<br/>shadow_factor · FLOAT<br/>shadow_smoothing · FLOAT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>shadow_map · IMAGE<br/>highlight_map · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `shadow_threshold` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `shadow_factor` | `FLOAT` | -12.0 ～ 12.0 |
| 必填 | `shadow_smoothing` | `FLOAT` | -255.0 ～ 255.0 |
| 必填 | `highlight_threshold` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `highlight_factor` | `FLOAT` | -12.0 ～ 12.0 |
| 必填 | `highlight_smoothing` | `FLOAT` | -255.0 ～ 255.0 |
| 必填 | `simplify_isolation` | `FLOAT` | -255.0 ～ 255.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `shadow_map` | `IMAGE` | 图像批次 |
| 输出 3 | `highlight_map` | `IMAGE` | 图像批次 |

<a name="node-37"></a>

### Image Analyze

工作流标识 `Image Analyze`　·　菜单 `WAS Suite/Image/Analyze`

```mermaid
flowchart LR
    N["Image Analyze"]
    A["image · IMAGE<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `Black White Levels` / `RGB Levels` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### Image Color Palette

工作流标识 `Image Color Palette`　·　菜单 `WAS Suite/Image/Analyze`

```mermaid
flowchart LR
    N["Image Color Palette"]
    A["image · IMAGE<br/>colors · INT<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>color_palettes · LIST"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `colors` | `INT` | 8 ～ 256 |
| 必填 | `mode` | `COMBO` | `Chart` / `back_to_back` |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `color_palettes` | `LIST` | — |

<a name="node-39"></a>

### Image to Seed

工作流标识 `Image to Seed`　·　菜单 `WAS Suite/Image/Analyze`

```mermaid
flowchart LR
    N["Image to Seed"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `INT` | `INT` | 列表 |

<a name="node-40"></a>

### Bounded Image Blend

工作流标识 `Bounded Image Blend`　·　菜单 `WAS Suite/Image/Bound`

```mermaid
flowchart LR
    N["Bounded Image Blend"]
    A["target · IMAGE<br/>target_bounds · IMAGE_BOUNDS<br/>source · IMAGE<br/>blend_factor · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `IMAGE` | 图像批次 |
| 必填 | `target_bounds` | `IMAGE_BOUNDS` | — |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `blend_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `feathering` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
