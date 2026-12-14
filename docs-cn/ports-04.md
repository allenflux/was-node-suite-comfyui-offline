# WAS Node Suite · 接线图册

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

![Image Rembg (Remove Background) · 接线图](art/node-031.svg)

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

![MiDaS Depth Approximation · 接线图](art/node-032.svg)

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

![MiDaS Mask Image · 接线图](art/node-033.svg)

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

![Image Levels Adjustment · 接线图](art/node-034.svg)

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

![Image Rotate Hue · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `hue_shift` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-36"></a>

### Image Shadows and Highlights

工作流标识 `Image Shadows and Highlights`　·　菜单 `WAS Suite/Image/Adjustment`

![Image Shadows and Highlights · 接线图](art/node-036.svg)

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

![Image Analyze · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `Black White Levels` / `RGB Levels` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### Image Color Palette

工作流标识 `Image Color Palette`　·　菜单 `WAS Suite/Image/Analyze`

![Image Color Palette · 接线图](art/node-038.svg)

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

![Image to Seed · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `INT` | `INT` | 列表 |

<a name="node-40"></a>

### Bounded Image Blend

工作流标识 `Bounded Image Blend`　·　菜单 `WAS Suite/Image/Bound`

![Bounded Image Blend · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `target` | `IMAGE` | 图像批次 |
| 必填 | `target_bounds` | `IMAGE_BOUNDS` | — |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `blend_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `feathering` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
