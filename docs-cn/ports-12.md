# WAS Node Suite · 接线图册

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

![Image Remove Background (Alpha) · 接线图](art/node-111.svg)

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

![Image Remove Color · 接线图](art/node-112.svg)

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

![Image Seamless Texture · 接线图](art/node-113.svg)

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

![Image Select Channel · 接线图](art/node-114.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-115"></a>

### Image Select Color

工作流标识 `Image Select Color`　·　菜单 `WAS Suite/Image/Process`

![Image Select Color · 接线图](art/node-115.svg)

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

![Image Threshold · 接线图](art/node-116.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-117"></a>

### Image Tiled

工作流标识 `Image Tiled`　·　菜单 `WAS Suite/Image/Process`

![Image Tiled · 接线图](art/node-117.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `num_tiles` | `INT` | 2 ～ 64 |
| 输出 1 | `IMAGES` | `IMAGE` | 图像批次 |

<a name="node-118"></a>

### Image Displacement Warp

工作流标识 `Image Displacement Warp`　·　菜单 `WAS Suite/Image/Transform`

![Image Displacement Warp · 接线图](art/node-118.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `displacement_maps` | `IMAGE` | 图像批次 |
| 必填 | `amplitude` | `FLOAT` | -4096 ～ 4096 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-119"></a>

### Image Flip

工作流标识 `Image Flip`　·　菜单 `WAS Suite/Image/Transform`

![Image Flip · 接线图](art/node-119.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `horizontal` / `vertical` |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-120"></a>

### Image Padding

工作流标识 `Image Padding`　·　菜单 `WAS Suite/Image/Transform`

![Image Padding · 接线图](art/node-120.svg)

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
