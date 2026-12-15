# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Load Image Batch](#node-21) | `Load Image Batch` | 7 / 1 | `IMAGE` · `STRING` |
| [Load Text File](#node-22) | `Load Text File` | 2 / 0 | `STRING` · `DICT` |
| [Save Text File](#node-23) | `Save Text File` | 5 / 3 | Output node |
| [Image Batch](#node-24) | `Image Batch` | 0 / 4 | `IMAGE` |
| [Image Blank](#node-25) | `Image Blank` | 5 / 0 | `IMAGE` |
| [Image Blend](#node-26) | `Image Blend` | 3 / 0 | `IMAGE` |
| [Image Blend by Mask](#node-27) | `Image Blend by Mask` | 4 / 0 | `IMAGE` |
| [Image Blending Mode](#node-28) | `Image Blending Mode` | 4 / 0 | `IMAGE` |
| [Images to Linear](#node-29) | `Images to Linear` | 1 / 0 | `IMAGE` |
| [Images to RGB](#node-30) | `Images to RGB` | 1 / 0 | `IMAGE` |

<a name="node-21"></a>

### Load Image Batch

Workflow ID `Load Image Batch` · Menu `WAS Suite/IO`

![Load Image Batch · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `single_image` / `incremental_image` / `random` |
| Required | `seed` | `INT` | Integer |
| Required | `index` | `INT` | 0 to 150000 |
| Required | `label` | `STRING` | Text |
| Required | `path` | `STRING` | Text |
| Required | `pattern` | `STRING` | Text |
| Required | `allow_RGBA_output` | `COMBO` | Dropdown |
| Optional | `filename_text_extension` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `filename_text` | `STRING` | Text |

<a name="node-22"></a>

### Load Text File

Workflow ID `Load Text File` · Menu `WAS Suite/IO`

![Load Text File · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file_path` | `STRING` | Text |
| Required | `dictionary_name` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |
| Output 2 | `DICT` | `DICT` | — |

<a name="node-23"></a>

### Save Text File

Workflow ID `Save Text File` · Menu `WAS Suite/IO`

![Save Text File · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `path` | `STRING` | Text |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `filename_delimiter` | `STRING` | Text |
| Required | `filename_number_padding` | `INT` | 0 to 9 |
| Optional | `file_extension` | `STRING` | Text |
| Optional | `encoding` | `STRING` | Text |
| Optional | `filename_suffix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-24"></a>

### Image Batch

Workflow ID `Image Batch` · Menu `WAS Suite/Image`

![Image Batch · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `images_a` | `IMAGE` | Image batch |
| Optional | `images_b` | `IMAGE` | Image batch |
| Optional | `images_c` | `IMAGE` | Image batch |
| Optional | `images_d` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-25"></a>

### Image Blank

Workflow ID `Image Blank` · Menu `WAS Suite/Image`

![Image Blank · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 8 to 4096 |
| Required | `height` | `INT` | 8 to 4096 |
| Required | `red` | `INT` | 0 to 255 |
| Required | `green` | `INT` | 0 to 255 |
| Required | `blue` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-26"></a>

### Image Blend

Workflow ID `Image Blend` · Menu `WAS Suite/Image`

![Image Blend · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `blend_percentage` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-27"></a>

### Image Blend by Mask

Workflow ID `Image Blend by Mask` · Menu `WAS Suite/Image`

![Image Blend by Mask · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `mask` | `IMAGE` | Image batch |
| Required | `blend_percentage` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-28"></a>

### Image Blending Mode

Workflow ID `Image Blending Mode` · Menu `WAS Suite/Image`

![Image Blending Mode · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `blend_percentage` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-29"></a>

### Images to Linear

Workflow ID `Images to Linear` · Menu `WAS Suite/Image`

![Images to Linear · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-30"></a>

### Images to RGB

Workflow ID `Images to RGB` · Menu `WAS Suite/Image`

![Images to RGB · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
