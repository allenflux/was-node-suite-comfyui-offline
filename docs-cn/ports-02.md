# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Bounds to Console](#node-11) | `Image Bounds to Console` | 2 / 0 | `IMAGE_BOUNDS` |
| [Samples Passthrough (Stat System)](#node-12) | `Samples Passthrough (Stat System)` | 1 / 0 | `LATENT` |
| [Text to Console](#node-13) | `Text to Console` | 2 / 0 | `STRING` |
| [Image History Loader](#node-14) | `Image History Loader` | 1 / 0 | `IMAGE` · `STRING` |
| [Text File History Loader](#node-15) | `Text File History Loader` | 2 / 0 | `STRING` · `DICT` |
| [Cache Node](#node-16) | `Cache Node` | 3 / 4 | `STRING` |
| [Image Load](#node-17) | `Image Load` | 2 / 1 | `IMAGE` · `MASK` · `STRING` |
| [Image Save](#node-18) | `Image Save` | 16 / 0 | `IMAGE` · `STRING` |
| [Image Send HTTP](#node-19) | `Image Send HTTP` | 4 / 1 | `INT` · `STRING` |
| [Load Cache](#node-20) | `Load Cache` | 3 / 0 | `LATENT` · `IMAGE` · `CONDITIONING` |

<a name="node-11"></a>

### Image Bounds to Console

工作流标识 `Image Bounds to Console`　·　菜单 `WAS Suite/Debug`

![Image Bounds to Console · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_bounds` | `IMAGE_BOUNDS` | — |
| 必填 | `label` | `STRING` | 文本 |
| 输出 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

可作为工作流执行终点。

<a name="node-12"></a>

### Samples Passthrough (Stat System)

工作流标识 `Samples Passthrough (Stat System)`　·　菜单 `WAS Suite/Debug`

![Samples Passthrough (Stat System) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-13"></a>

### Text to Console

工作流标识 `Text to Console`　·　菜单 `WAS Suite/Debug`

![Text to Console · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `label` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-14"></a>

### Image History Loader

工作流标识 `Image History Loader`　·　菜单 `WAS Suite/History`

![Image History Loader · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `filename_text` | `STRING` | 文本 |

<a name="node-15"></a>

### Text File History Loader

工作流标识 `Text File History Loader`　·　菜单 `WAS Suite/History`

![Text File History Loader · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file` | `COMBO` | 下拉选项 |
| 必填 | `dictionary_name` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |
| 输出 2 | `DICT` | `DICT` | — |

<a name="node-16"></a>

### Cache Node

工作流标识 `Cache Node`　·　菜单 `WAS Suite/IO`

![Cache Node · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_suffix` | `STRING` | 文本 |
| 必填 | `image_suffix` | `STRING` | 文本 |
| 必填 | `conditioning_suffix` | `STRING` | 文本 |
| 可选 | `output_path` | `STRING` | 文本 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 1 | `latent_filename` | `STRING` | 文本 |
| 输出 2 | `image_filename` | `STRING` | 文本 |
| 输出 3 | `conditioning_filename` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-17"></a>

### Image Load

工作流标识 `Image Load`　·　菜单 `WAS Suite/IO`

![Image Load · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_path` | `STRING` | 文本 |
| 必填 | `RGBA` | `COMBO` | 下拉选项 |
| 可选 | `filename_text_extension` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `filename_text` | `STRING` | 文本 |

<a name="node-18"></a>

### Image Save

工作流标识 `Image Save`　·　菜单 `WAS Suite/IO`

![Image Save · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `filename_delimiter` | `STRING` | 文本 |
| 必填 | `filename_number_padding` | `INT` | 1 ～ 9 |
| 必填 | `filename_number_start` | `COMBO` | 下拉选项 |
| 必填 | `extension` | `COMBO` | 下拉选项 |
| 必填 | `dpi` | `INT` | 1 ～ 2400 |
| 必填 | `quality` | `INT` | 1 ～ 100 |
| 必填 | `optimize_image` | `COMBO` | 下拉选项 |
| 必填 | `lossless_webp` | `COMBO` | 下拉选项 |
| 必填 | `overwrite_mode` | `COMBO` | 下拉选项 |
| 必填 | `show_history` | `COMBO` | 下拉选项 |
| 必填 | `show_history_by_prefix` | `COMBO` | 下拉选项 |
| 必填 | `embed_workflow` | `COMBO` | 下拉选项 |
| 必填 | `show_previews` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `files` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-19"></a>

### Image Send HTTP

工作流标识 `Image Send HTTP`　·　菜单 `WAS Suite/IO`

![Image Send HTTP · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `url` | `STRING` | 文本 |
| 必填 | `method_type` | `COMBO` | 下拉选项 |
| 必填 | `request_field_name` | `STRING` | 文本 |
| 可选 | `additional_request_headers` | `DICT` | — |
| 输出 1 | `status_code` | `INT` | 整数 |
| 输出 2 | `result_text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-20"></a>

### Load Cache

工作流标识 `Load Cache`　·　菜单 `WAS Suite/IO`

![Load Cache · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_path` | `STRING` | 文本 |
| 必填 | `image_path` | `STRING` | 文本 |
| 必填 | `conditioning_path` | `STRING` | 文本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 3 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
