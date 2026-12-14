# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Create Grid Image](#node-101) | `Create Grid Image` | 9 / 0 | `IMAGE` |
| [Create Grid Image from Batch](#node-102) | `Create Grid Image from Batch` | 7 / 0 | `IMAGE` |
| [Image Crop Face](#node-103) | `Image Crop Face` | 3 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Location](#node-104) | `Image Crop Location` | 5 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Square Location](#node-105) | `Image Crop Square Location` | 4 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Mix RGB Channels](#node-106) | `Image Mix RGB Channels` | 3 / 0 | `IMAGE` |
| [Image Paste Crop](#node-107) | `Image Paste Crop` | 5 / 0 | `IMAGE` |
| [Image Paste Crop by Location](#node-108) | `Image Paste Crop by Location` | 8 / 0 | `IMAGE` |
| [Image Paste Face](#node-109) | `Image Paste Face` | 5 / 0 | `IMAGE` |
| [Image Pixelate](#node-110) | `Image Pixelate` | 7 / 3 | `IMAGE` |

<a name="node-101"></a>

### Create Grid Image

工作流标识 `Create Grid Image`　·　菜单 `WAS Suite/Image/Process`

![Create Grid Image · 接线图](art/node-101.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_path` | `STRING` | 文本 |
| 必填 | `pattern_glob` | `STRING` | 文本 |
| 必填 | `include_subfolders` | `COMBO` | 下拉选项 |
| 必填 | `border_width` | `INT` | 0 ～ 100 |
| 必填 | `number_of_columns` | `INT` | 1 ～ 24 |
| 必填 | `max_cell_size` | `INT` | 32 ～ 1280 |
| 必填 | `border_red` | `INT` | 0 ～ 255 |
| 必填 | `border_green` | `INT` | 0 ～ 255 |
| 必填 | `border_blue` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-102"></a>

### Create Grid Image from Batch

工作流标识 `Create Grid Image from Batch`　·　菜单 `WAS Suite/Image/Process`

![Create Grid Image from Batch · 接线图](art/node-102.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `border_width` | `INT` | 0 ～ 100 |
| 必填 | `number_of_columns` | `INT` | 1 ～ 24 |
| 必填 | `max_cell_size` | `INT` | 32 ～ 2048 |
| 必填 | `border_red` | `INT` | 0 ～ 255 |
| 必填 | `border_green` | `INT` | 0 ～ 255 |
| 必填 | `border_blue` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-103"></a>

### Image Crop Face

工作流标识 `Image Crop Face`　·　菜单 `WAS Suite/Image/Process`

![Image Crop Face · 接线图](art/node-103.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_padding_factor` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `cascade_xml` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-104"></a>

### Image Crop Location

工作流标识 `Image Crop Location`　·　菜单 `WAS Suite/Image/Process`

![Image Crop Location · 接线图](art/node-104.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `top` | `INT` | 0 ～ 10000000 |
| 必填 | `left` | `INT` | 0 ～ 10000000 |
| 必填 | `right` | `INT` | 0 ～ 10000000 |
| 必填 | `bottom` | `INT` | 0 ～ 10000000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-105"></a>

### Image Crop Square Location

工作流标识 `Image Crop Square Location`　·　菜单 `WAS Suite/Image/Process`

![Image Crop Square Location · 接线图](art/node-105.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `x` | `INT` | 0 ～ 24576 |
| 必填 | `y` | `INT` | 0 ～ 24576 |
| 必填 | `size` | `INT` | 5 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-106"></a>

### Image Mix RGB Channels

工作流标识 `Image Mix RGB Channels`　·　菜单 `WAS Suite/Image/Process`

![Image Mix RGB Channels · 接线图](art/node-106.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `red_channel` | `IMAGE` | 图像批次 |
| 必填 | `green_channel` | `IMAGE` | 图像批次 |
| 必填 | `blue_channel` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-107"></a>

### Image Paste Crop

工作流标识 `Image Paste Crop`　·　菜单 `WAS Suite/Image/Process`

![Image Paste Crop · 接线图](art/node-107.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_image` | `IMAGE` | 图像批次 |
| 必填 | `crop_data` | `CROP_DATA` | — |
| 必填 | `crop_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_sharpening` | `INT` | 0 ～ 3 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `IMAGE` | 图像批次 |

<a name="node-108"></a>

### Image Paste Crop by Location

工作流标识 `Image Paste Crop by Location`　·　菜单 `WAS Suite/Image/Process`

![Image Paste Crop by Location · 接线图](art/node-108.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_image` | `IMAGE` | 图像批次 |
| 必填 | `top` | `INT` | 0 ～ 10000000 |
| 必填 | `left` | `INT` | 0 ～ 10000000 |
| 必填 | `right` | `INT` | 0 ～ 10000000 |
| 必填 | `bottom` | `INT` | 0 ～ 10000000 |
| 必填 | `crop_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_sharpening` | `INT` | 0 ～ 3 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `IMAGE` | 图像批次 |

<a name="node-109"></a>

### Image Paste Face

工作流标识 `Image Paste Face`　·　菜单 `WAS Suite/Image/Process`

![Image Paste Face · 接线图](art/node-109.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `crop_image` | `IMAGE` | 图像批次 |
| 必填 | `crop_data` | `CROP_DATA` | — |
| 必填 | `crop_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_sharpening` | `INT` | 0 ～ 3 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK_IMAGE` | `IMAGE` | 图像批次 |

<a name="node-110"></a>

### Image Pixelate

工作流标识 `Image Pixelate`　·　菜单 `WAS Suite/Image/Process`

![Image Pixelate · 接线图](art/node-110.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `pixelation_size` | `FLOAT` | 16 ～ 480 |
| 必填 | `num_colors` | `FLOAT` | 2 ～ 256 |
| 必填 | `init_mode` | `COMBO` | 下拉选项 |
| 必填 | `max_iterations` | `FLOAT` | 1 ～ 256 |
| 必填 | `dither` | `COMBO` | 下拉选项 |
| 必填 | `dither_mode` | `COMBO` | 下拉选项 |
| 可选 | `color_palettes` | `LIST` | 接线输入 |
| 可选 | `color_palette_mode` | `COMBO` | 下拉选项 |
| 可选 | `reverse_palette` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
