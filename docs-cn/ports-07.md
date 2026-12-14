# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image SSDO (Direct Occlusion)](#node-61) | `Image SSDO (Direct Occlusion)` | 6 / 0 | `IMAGE` |
| [Image Style Filter](#node-62) | `Image Style Filter` | 2 / 0 | `IMAGE` |
| [Image Generate Gradient](#node-63) | `Image Generate Gradient` | 5 / 0 | `IMAGE` |
| [Image Perlin Noise](#node-64) | `Image Perlin Noise` | 6 / 0 | `IMAGE` |
| [Image Perlin Power Fractal](#node-65) | `Image Perlin Power Fractal` | 8 / 0 | `IMAGE` |
| [Image Power Noise](#node-66) | `Image Power Noise` | 6 / 0 | `IMAGE` |
| [Image to Noise](#node-67) | `Image to Noise` | 7 / 0 | `IMAGE` |
| [Image Voronoi Noise Filter](#node-68) | `Image Voronoi Noise Filter` | 5 / 2 | `IMAGE` |
| [CLIPSeg Batch Masking](#node-69) | `CLIPSeg Batch Masking` | 4 / 8 | `IMAGE` · `MASK` |
| [CLIPSeg Masking](#node-70) | `CLIPSeg Masking` | 2 / 1 | `MASK` · `IMAGE` |

<a name="node-61"></a>

### Image SSDO (Direct Occlusion)

工作流标识 `Image SSDO (Direct Occlusion)`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image SSDO (Direct Occlusion)"]
    A["images · IMAGE<br/>depth_images · IMAGE<br/>strength · FLOAT<br/>radius · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["composited_images · IMAGE<br/>ssdo_images · IMAGE<br/>ssdo_image_masks · IMAGE<br/>light_source_image_masks · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `depth_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `radius` | `FLOAT` | 0.01 ～ 1024 |
| 必填 | `specular_threshold` | `INT` | 0 ～ 255 |
| 必填 | `colored_occlusion` | `COMBO` | 下拉选项 |
| 输出 1 | `composited_images` | `IMAGE` | 图像批次 |
| 输出 2 | `ssdo_images` | `IMAGE` | 图像批次 |
| 输出 3 | `ssdo_image_masks` | `IMAGE` | 图像批次 |
| 输出 4 | `light_source_image_masks` | `IMAGE` | 图像批次 |

<a name="node-62"></a>

### Image Style Filter

工作流标识 `Image Style Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Style Filter"]
    A["image · IMAGE<br/>style · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-63"></a>

### Image Generate Gradient

工作流标识 `Image Generate Gradient`　·　菜单 `WAS Suite/Image/Generate`

```mermaid
flowchart LR
    N["Image Generate Gradient"]
    A["width · INT<br/>height · INT<br/>direction · COMBO<br/>tolerance · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `direction` | `COMBO` | `horizontal` / `vertical` |
| 必填 | `tolerance` | `INT` | 0 ～ 255 |
| 必填 | `gradient_stops` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-64"></a>

### Image Perlin Noise

工作流标识 `Image Perlin Noise`　·　菜单 `WAS Suite/Image/Generate/Noise`

```mermaid
flowchart LR
    N["Image Perlin Noise"]
    A["width · INT<br/>height · INT<br/>scale · INT<br/>octaves · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 2048 |
| 必填 | `scale` | `INT` | 2 ～ 2048 |
| 必填 | `octaves` | `INT` | 0 ～ 8 |
| 必填 | `persistence` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-65"></a>

### Image Perlin Power Fractal

工作流标识 `Image Perlin Power Fractal`　·　菜单 `WAS Suite/Image/Generate/Noise`

```mermaid
flowchart LR
    N["Image Perlin Power Fractal"]
    A["width · INT<br/>height · INT<br/>scale · INT<br/>octaves · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8192 |
| 必填 | `height` | `INT` | 64 ～ 8192 |
| 必填 | `scale` | `INT` | 2 ～ 2048 |
| 必填 | `octaves` | `INT` | 0 ～ 8 |
| 必填 | `persistence` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `lacunarity` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `exponent` | `FLOAT` | 0.01 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-66"></a>

### Image Power Noise

工作流标识 `Image Power Noise`　·　菜单 `WAS Suite/Image/Generate/Noise`

```mermaid
flowchart LR
    N["Image Power Noise"]
    A["width · INT<br/>height · INT<br/>frequency · FLOAT<br/>attenuation · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `frequency` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `attenuation` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `noise_type` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-67"></a>

### Image to Noise

工作流标识 `Image to Noise`　·　菜单 `WAS Suite/Image/Generate/Noise`

```mermaid
flowchart LR
    N["Image to Noise"]
    A["images · IMAGE<br/>num_colors · INT<br/>black_mix · INT<br/>gaussian_mix · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `num_colors` | `INT` | 2 ～ 256 |
| 必填 | `black_mix` | `INT` | 0 ～ 20 |
| 必填 | `gaussian_mix` | `FLOAT` | 0 ～ 1024 |
| 必填 | `brightness` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `output_mode` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-68"></a>

### Image Voronoi Noise Filter

工作流标识 `Image Voronoi Noise Filter`　·　菜单 `WAS Suite/Image/Generate/Noise`

```mermaid
flowchart LR
    N["Image Voronoi Noise Filter"]
    A["width · INT<br/>height · INT<br/>density · INT<br/>modulator · INT<br/>另有 1 项"] -->|必填| N
    B["flat · COMBO<br/>RGB_output · COMBO"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 4096 |
| 必填 | `height` | `INT` | 64 ～ 4096 |
| 必填 | `density` | `INT` | 10 ～ 256 |
| 必填 | `modulator` | `INT` | 0 ～ 8 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `flat` | `COMBO` | 下拉选项 |
| 可选 | `RGB_output` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### CLIPSeg Batch Masking

工作流标识 `CLIPSeg Batch Masking`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["CLIPSeg Batch Masking"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>text_a · STRING<br/>text_b · STRING"] -->|必填| N
    B["image_c · IMAGE<br/>image_d · IMAGE<br/>image_e · IMAGE<br/>image_f · IMAGE<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["IMAGES_BATCH · IMAGE<br/>MASKS_BATCH · MASK<br/>MASK_IMAGES_BATCH · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `text_a` | `STRING` | 文本 |
| 必填 | `text_b` | `STRING` | 文本 |
| 可选 | `image_c` | `IMAGE` | 图像批次 |
| 可选 | `image_d` | `IMAGE` | 图像批次 |
| 可选 | `image_e` | `IMAGE` | 图像批次 |
| 可选 | `image_f` | `IMAGE` | 图像批次 |
| 可选 | `text_c` | `STRING` | 文本 |
| 可选 | `text_d` | `STRING` | 文本 |
| 可选 | `text_e` | `STRING` | 文本 |
| 可选 | `text_f` | `STRING` | 文本 |
| 输出 1 | `IMAGES_BATCH` | `IMAGE` | 图像批次 |
| 输出 2 | `MASKS_BATCH` | `MASK` | 遮罩 |
| 输出 3 | `MASK_IMAGES_BATCH` | `IMAGE` | 图像批次 |

<a name="node-70"></a>

### CLIPSeg Masking

工作流标识 `CLIPSeg Masking`　·　菜单 `WAS Suite/Image/Masking`

```mermaid
flowchart LR
    N["CLIPSeg Masking"]
    A["image · IMAGE<br/>text · STRING"] -->|必填| N
    B["clipseg_model · CLIPSEG_MODEL"] -->|可选| N
    N -->|输出| Z["MASK<br/>MASK_IMAGE · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `clipseg_model` | `CLIPSEG_MODEL` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |
| 输出 2 | `MASK_IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
