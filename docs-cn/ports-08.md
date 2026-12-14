# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Convert Masks to Images](#node-71) | `Convert Masks to Images` | 1 / 0 | `IMAGE` |
| [Image to Latent Mask](#node-72) | `Image to Latent Mask` | 2 / 0 | `MASK` |
| [Mask Arbitrary Region](#node-73) | `Mask Arbitrary Region` | 3 / 0 | `MASK` |
| [Mask Batch](#node-74) | `Mask Batch` | 0 / 4 | `MASK` |
| [Mask Batch to Mask](#node-75) | `Mask Batch to Mask` | 2 / 0 | `MASK` |
| [Mask Ceiling Region](#node-76) | `Mask Ceiling Region` | 1 / 0 | `MASK` |
| [Mask Crop Dominant Region](#node-77) | `Mask Crop Dominant Region` | 2 / 0 | `MASK` |
| [Mask Crop Minority Region](#node-78) | `Mask Crop Minority Region` | 2 / 0 | `MASK` |
| [Mask Crop Region](#node-79) | `Mask Crop Region` | 3 / 0 | `MASK` · `CROP_DATA` · `INT` |
| [Mask Dilate Region](#node-80) | `Mask Dilate Region` | 2 / 0 | `MASK` |

<a name="node-71"></a>

### Convert Masks to Images

工作流标识 `Convert Masks to Images`　·　菜单 `WAS Suite/Image/Masking`

![Convert Masks to Images · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `IMAGES` | `IMAGE` | 图像批次 |

<a name="node-72"></a>

### Image to Latent Mask

工作流标识 `Image to Latent Mask`　·　菜单 `WAS Suite/Image/Masking`

![Image to Latent Mask · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `channel` | `COMBO` | 下拉选项 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-73"></a>

### Mask Arbitrary Region

工作流标识 `Mask Arbitrary Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Arbitrary Region · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `size` | `INT` | 1 ～ 4096 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-74"></a>

### Mask Batch

工作流标识 `Mask Batch`　·　菜单 `WAS Suite/Image/Masking`

![Mask Batch · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `masks_a` | `MASK` | 遮罩 |
| 可选 | `masks_b` | `MASK` | 遮罩 |
| 可选 | `masks_c` | `MASK` | 遮罩 |
| 可选 | `masks_d` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-75"></a>

### Mask Batch to Mask

工作流标识 `Mask Batch to Mask`　·　菜单 `WAS Suite/Image/Masking`

![Mask Batch to Mask · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `batch_number` | `INT` | 0 ～ 64 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-76"></a>

### Mask Ceiling Region

工作流标识 `Mask Ceiling Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Ceiling Region · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-77"></a>

### Mask Crop Dominant Region

工作流标识 `Mask Crop Dominant Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Crop Dominant Region · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-78"></a>

### Mask Crop Minority Region

工作流标识 `Mask Crop Minority Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Crop Minority Region · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-79"></a>

### Mask Crop Region

工作流标识 `Mask Crop Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Crop Region · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 必填 | `region_type` | `COMBO` | 下拉选项 |
| 输出 1 | `cropped_mask` | `MASK` | 遮罩 |
| 输出 2 | `crop_data` | `CROP_DATA` | — |
| 输出 3 | `top_int` | `INT` | 整数 |
| 输出 4 | `left_int` | `INT` | 整数 |
| 输出 5 | `right_int` | `INT` | 整数 |
| 输出 6 | `bottom_int` | `INT` | 整数 |
| 输出 7 | `width_int` | `INT` | 整数 |
| 输出 8 | `height_int` | `INT` | 整数 |

<a name="node-80"></a>

### Mask Dilate Region

工作流标识 `Mask Dilate Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Dilate Region · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `iterations` | `INT` | 1 ～ 64 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
