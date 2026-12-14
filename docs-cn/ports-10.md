# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Mask Smooth Region](#node-91) | `Mask Smooth Region` | 2 / 0 | `MASK` |
| [Mask Threshold Region](#node-92) | `Mask Threshold Region` | 3 / 0 | `MASK` |
| [Masks Add](#node-93) | `Masks Add` | 2 / 0 | `MASK` |
| [Masks Combine Batch](#node-94) | `Masks Combine Batch` | 1 / 0 | `MASK` |
| [Masks Combine Regions](#node-95) | `Masks Combine Regions` | 2 / 4 | `MASK` |
| [Masks Subtract](#node-96) | `Masks Subtract` | 2 / 0 | `MASK` |
| [SAM Image Mask](#node-97) | `SAM Image Mask` | 3 / 0 | `IMAGE` · `MASK` |
| [SAM Model Loader](#node-98) | `SAM Model Loader` | 1 / 0 | `SAM_MODEL` |
| [SAM Parameters](#node-99) | `SAM Parameters` | 2 / 0 | `SAM_PARAMETERS` |
| [SAM Parameters Combine](#node-100) | `SAM Parameters Combine` | 2 / 0 | `SAM_PARAMETERS` |

<a name="node-91"></a>

### Mask Smooth Region

工作流标识 `Mask Smooth Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Smooth Region · 接线图](art/node-091.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `sigma` | `FLOAT` | 0.0 ～ 128.0 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-92"></a>

### Mask Threshold Region

工作流标识 `Mask Threshold Region`　·　菜单 `WAS Suite/Image/Masking`

![Mask Threshold Region · 接线图](art/node-092.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `black_threshold` | `INT` | 0 ～ 255 |
| 必填 | `white_threshold` | `INT` | 0 ～ 255 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-93"></a>

### Masks Add

工作流标识 `Masks Add`　·　菜单 `WAS Suite/Image/Masking`

![Masks Add · 接线图](art/node-093.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks_a` | `MASK` | 遮罩 |
| 必填 | `masks_b` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-94"></a>

### Masks Combine Batch

工作流标识 `Masks Combine Batch`　·　菜单 `WAS Suite/Image/Masking`

![Masks Combine Batch · 接线图](art/node-094.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-95"></a>

### Masks Combine Regions

工作流标识 `Masks Combine Regions`　·　菜单 `WAS Suite/Image/Masking`

![Masks Combine Regions · 接线图](art/node-095.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask_a` | `MASK` | 遮罩 |
| 必填 | `mask_b` | `MASK` | 遮罩 |
| 可选 | `mask_c` | `MASK` | 遮罩 |
| 可选 | `mask_d` | `MASK` | 遮罩 |
| 可选 | `mask_e` | `MASK` | 遮罩 |
| 可选 | `mask_f` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-96"></a>

### Masks Subtract

工作流标识 `Masks Subtract`　·　菜单 `WAS Suite/Image/Masking`

![Masks Subtract · 接线图](art/node-096.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks_a` | `MASK` | 遮罩 |
| 必填 | `masks_b` | `MASK` | 遮罩 |
| 输出 1 | `MASKS` | `MASK` | 遮罩 |

<a name="node-97"></a>

### SAM Image Mask

工作流标识 `SAM Image Mask`　·　菜单 `WAS Suite/Image/Masking`

![SAM Image Mask · 接线图](art/node-097.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sam_model` | `SAM_MODEL` | — |
| 必填 | `sam_parameters` | `SAM_PARAMETERS` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-98"></a>

### SAM Model Loader

工作流标识 `SAM Model Loader`　·　菜单 `WAS Suite/Image/Masking`

![SAM Model Loader · 接线图](art/node-098.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_size` | `COMBO` | 下拉选项 |
| 输出 1 | `SAM_MODEL` | `SAM_MODEL` | — |

<a name="node-99"></a>

### SAM Parameters

工作流标识 `SAM Parameters`　·　菜单 `WAS Suite/Image/Masking`

![SAM Parameters · 接线图](art/node-099.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `points` | `STRING` | 文本 |
| 必填 | `labels` | `STRING` | 文本 |
| 输出 1 | `SAM_PARAMETERS` | `SAM_PARAMETERS` | — |

<a name="node-100"></a>

### SAM Parameters Combine

工作流标识 `SAM Parameters Combine`　·　菜单 `WAS Suite/Image/Masking`

![SAM Parameters Combine · 接线图](art/node-100.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sam_parameters_a` | `SAM_PARAMETERS` | — |
| 必填 | `sam_parameters_b` | `SAM_PARAMETERS` | — |
| 输出 1 | `SAM_PARAMETERS` | `SAM_PARAMETERS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
