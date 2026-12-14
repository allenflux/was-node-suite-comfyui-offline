# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image fDOF Filter](#node-51) | `Image fDOF Filter` | 5 / 0 | `IMAGE` |
| [Image Film Grain](#node-52) | `Image Film Grain` | 5 / 0 | `IMAGE` |
| [Image Filter Adjustments](#node-53) | `Image Filter Adjustments` | 9 / 0 | `IMAGE` |
| [Image Gradient Map](#node-54) | `Image Gradient Map` | 3 / 0 | `IMAGE` |
| [Image High Pass Filter](#node-55) | `Image High Pass Filter` | 5 / 0 | `IMAGE` |
| [Image Lucy Sharpen](#node-56) | `Image Lucy Sharpen` | 3 / 0 | `IMAGE` |
| [Image Median Filter](#node-57) | `Image Median Filter` | 4 / 0 | `IMAGE` |
| [Image Monitor Effects Filter](#node-58) | `Image Monitor Effects Filter` | 4 / 0 | `IMAGE` |
| [Image Nova Filter](#node-59) | `Image Nova Filter` | 3 / 0 | `IMAGE` |
| [Image SSAO (Ambient Occlusion)](#node-60) | `Image SSAO (Ambient Occlusion)` | 8 / 0 | `IMAGE` |

<a name="node-51"></a>

### Image fDOF Filter

工作流标识 `Image fDOF Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image fDOF Filter"]
    A["image · IMAGE<br/>depth · IMAGE<br/>mode · COMBO<br/>radius · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `depth` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `mock` / `gaussian` / `box` |
| 必填 | `radius` | `INT` | 1 ～ 128 |
| 必填 | `samples` | `INT` | 1 ～ 3 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### Image Film Grain

工作流标识 `Image Film Grain`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Film Grain"]
    A["image · IMAGE<br/>density · FLOAT<br/>intensity · FLOAT<br/>highlights · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `density` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `intensity` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `highlights` | `FLOAT` | 0.01 ～ 255.0 |
| 必填 | `supersample_factor` | `INT` | 1 ～ 8 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-53"></a>

### Image Filter Adjustments

工作流标识 `Image Filter Adjustments`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Filter Adjustments"]
    A["image · IMAGE<br/>brightness · FLOAT<br/>contrast · FLOAT<br/>saturation · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `brightness` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `contrast` | `FLOAT` | -1.0 ～ 2.0 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `sharpness` | `FLOAT` | -5.0 ～ 5.0 |
| 必填 | `blur` | `INT` | 0 ～ 16 |
| 必填 | `gaussian_blur` | `FLOAT` | 0.0 ～ 1024.0 |
| 必填 | `edge_enhance` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `detail_enhance` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-54"></a>

### Image Gradient Map

工作流标识 `Image Gradient Map`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Gradient Map"]
    A["image · IMAGE<br/>gradient_image · IMAGE<br/>flip_left_right · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `gradient_image` | `IMAGE` | 图像批次 |
| 必填 | `flip_left_right` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-55"></a>

### Image High Pass Filter

工作流标识 `Image High Pass Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image High Pass Filter"]
    A["images · IMAGE<br/>radius · INT<br/>strength · FLOAT<br/>color_output · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `radius` | `INT` | 1 ～ 500 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 255.0 |
| 必填 | `color_output` | `COMBO` | 下拉选项 |
| 必填 | `neutral_background` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-56"></a>

### Image Lucy Sharpen

工作流标识 `Image Lucy Sharpen`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Lucy Sharpen"]
    A["images · IMAGE<br/>iterations · INT<br/>kernel_size · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `iterations` | `INT` | 1 ～ 12 |
| 必填 | `kernel_size` | `INT` | 1 ～ 16 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-57"></a>

### Image Median Filter

工作流标识 `Image Median Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Median Filter"]
    A["image · IMAGE<br/>diameter · INT<br/>sigma_color · FLOAT<br/>sigma_space · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `diameter` | `INT` | 0.1 ～ 255 |
| 必填 | `sigma_color` | `FLOAT` | -255.0 ～ 255.0 |
| 必填 | `sigma_space` | `FLOAT` | -255.0 ～ 255.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-58"></a>

### Image Monitor Effects Filter

工作流标识 `Image Monitor Effects Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Monitor Effects Filter"]
    A["image · IMAGE<br/>mode · COMBO<br/>amplitude · INT<br/>offset · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `Digital Distortion` / `Signal Distortion` / `TV Distortion` |
| 必填 | `amplitude` | `INT` | 1 ～ 255 |
| 必填 | `offset` | `INT` | 1 ～ 255 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-59"></a>

### Image Nova Filter

工作流标识 `Image Nova Filter`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image Nova Filter"]
    A["image · IMAGE<br/>amplitude · FLOAT<br/>frequency · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `amplitude` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `frequency` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-60"></a>

### Image SSAO (Ambient Occlusion)

工作流标识 `Image SSAO (Ambient Occlusion)`　·　菜单 `WAS Suite/Image/Filter`

```mermaid
flowchart LR
    N["Image SSAO (Ambient Occlusion)"]
    A["images · IMAGE<br/>depth_images · IMAGE<br/>strength · FLOAT<br/>radius · FLOAT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["composited_images · IMAGE<br/>ssao_images · IMAGE<br/>specular_mask_images · IMAGE"]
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
| 必填 | `ao_blur` | `FLOAT` | 0.01 ～ 1024 |
| 必填 | `specular_threshold` | `INT` | 0 ～ 255 |
| 必填 | `enable_specular_masking` | `COMBO` | 下拉选项 |
| 必填 | `tile_size` | `INT` | 1 ～ 512 |
| 输出 1 | `composited_images` | `IMAGE` | 图像批次 |
| 输出 2 | `ssao_images` | `IMAGE` | 图像批次 |
| 输出 3 | `specular_mask_images` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
