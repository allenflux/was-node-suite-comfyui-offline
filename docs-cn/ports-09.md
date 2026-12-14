# WAS Node Suite · 接线图册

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

![Mask Dominant Region · 接线图](art/node-081.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-82"></a>

### Mask Erode Region

工作流标识 `Mask Erode Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Erode Region · 接线图](art/node-082.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `iterations` | `INT` | 1 ～ 64 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-83"></a>

### Mask Fill Holes

工作流标识 `Mask Fill Holes`　·　菜单 `WAS Suite/Image/Masking`

![Mask Fill Holes · 接线图](art/node-083.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-84"></a>

### Mask Floor Region

工作流标识 `Mask Floor Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Floor Region · 接线图](art/node-084.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-85"></a>

### Mask Gaussian Region

工作流标识 `Mask Gaussian Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Gaussian Region · 接线图](art/node-085.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `radius` | `FLOAT` | 0.0 ～ 1024 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-86"></a>

### Mask Invert

工作流标识 `Mask Invert`　·　菜单 `WAS Suite/Image/Masking`

![Mask Invert · 接线图](art/node-086.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-87"></a>

### Mask Minority Region

工作流标识 `Mask Minority Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Minority Region · 接线图](art/node-087.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-88"></a>

### Mask Paste Region

工作流标识 `Mask Paste Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Paste Region · 接线图](art/node-088.svg)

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

![Mask Rect Area · 接线图](art/node-089.svg)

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

![Mask Rect Area (Advanced) · 接线图](art/node-090.svg)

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
