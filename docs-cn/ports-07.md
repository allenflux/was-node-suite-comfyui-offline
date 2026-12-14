# WAS Node Suite · 接线图册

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

![Image SSDO (Direct Occlusion) · 接线图](art/node-061.svg)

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

![Image Style Filter · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `style` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-63"></a>

### Image Generate Gradient

工作流标识 `Image Generate Gradient`　·　菜单 `WAS Suite/Image/Generate`

![Image Generate Gradient · 接线图](art/node-063.svg)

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

![Image Perlin Noise · 接线图](art/node-064.svg)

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

![Image Perlin Power Fractal · 接线图](art/node-065.svg)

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

![Image Power Noise · 接线图](art/node-066.svg)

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

![Image to Noise · 接线图](art/node-067.svg)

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

![Image Voronoi Noise Filter · 接线图](art/node-068.svg)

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

![CLIPSeg Batch Masking · 接线图](art/node-069.svg)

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

![CLIPSeg Masking · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `clipseg_model` | `CLIPSEG_MODEL` | — |
| 输出 1 | `MASK` | `MASK` | 遮罩 |
| 输出 2 | `MASK_IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
