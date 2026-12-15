# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Image Bounds to Console` · Menu `WAS Suite/Debug`

![Image Bounds to Console · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_bounds` | `IMAGE_BOUNDS` | — |
| Required | `label` | `STRING` | Text |
| Output 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

This node can serve as a workflow output.

<a name="node-12"></a>

### Samples Passthrough (Stat System)

Workflow ID `Samples Passthrough (Stat System)` · Menu `WAS Suite/Debug`

![Samples Passthrough (Stat System) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `samples` | `LATENT` | Latent samples |

<a name="node-13"></a>

### Text to Console

Workflow ID `Text to Console` · Menu `WAS Suite/Debug`

![Text to Console · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `label` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-14"></a>

### Image History Loader

Workflow ID `Image History Loader` · Menu `WAS Suite/History`

![Image History Loader · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `filename_text` | `STRING` | Text |

<a name="node-15"></a>

### Text File History Loader

Workflow ID `Text File History Loader` · Menu `WAS Suite/History`

![Text File History Loader · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file` | `COMBO` | Dropdown |
| Required | `dictionary_name` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |
| Output 2 | `DICT` | `DICT` | — |

<a name="node-16"></a>

### Cache Node

Workflow ID `Cache Node` · Menu `WAS Suite/IO`

![Cache Node · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_suffix` | `STRING` | Text |
| Required | `image_suffix` | `STRING` | Text |
| Required | `conditioning_suffix` | `STRING` | Text |
| Optional | `output_path` | `STRING` | Text |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `conditioning` | `CONDITIONING` | Conditioning |
| Output 1 | `latent_filename` | `STRING` | Text |
| Output 2 | `image_filename` | `STRING` | Text |
| Output 3 | `conditioning_filename` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-17"></a>

### Image Load

Workflow ID `Image Load` · Menu `WAS Suite/IO`

![Image Load · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_path` | `STRING` | Text |
| Required | `RGBA` | `COMBO` | Dropdown |
| Optional | `filename_text_extension` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `filename_text` | `STRING` | Text |

<a name="node-18"></a>

### Image Save

Workflow ID `Image Save` · Menu `WAS Suite/IO`

![Image Save · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `output_path` | `STRING` | Text |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `filename_delimiter` | `STRING` | Text |
| Required | `filename_number_padding` | `INT` | 1 to 9 |
| Required | `filename_number_start` | `COMBO` | Dropdown |
| Required | `extension` | `COMBO` | Dropdown |
| Required | `dpi` | `INT` | 1 to 2400 |
| Required | `quality` | `INT` | 1 to 100 |
| Required | `optimize_image` | `COMBO` | Dropdown |
| Required | `lossless_webp` | `COMBO` | Dropdown |
| Required | `overwrite_mode` | `COMBO` | Dropdown |
| Required | `show_history` | `COMBO` | Dropdown |
| Required | `show_history_by_prefix` | `COMBO` | Dropdown |
| Required | `embed_workflow` | `COMBO` | Dropdown |
| Required | `show_previews` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `files` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-19"></a>

### Image Send HTTP

Workflow ID `Image Send HTTP` · Menu `WAS Suite/IO`

![Image Send HTTP · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `url` | `STRING` | Text |
| Required | `method_type` | `COMBO` | Dropdown |
| Required | `request_field_name` | `STRING` | Text |
| Optional | `additional_request_headers` | `DICT` | — |
| Output 1 | `status_code` | `INT` | Integer |
| Output 2 | `result_text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-20"></a>

### Load Cache

Workflow ID `Load Cache` · Menu `WAS Suite/IO`

![Load Cache · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_path` | `STRING` | Text |
| Required | `image_path` | `STRING` | Text |
| Required | `conditioning_path` | `STRING` | Text |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `IMAGE` | `IMAGE` | Image batch |
| Output 3 | `CONDITIONING` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
