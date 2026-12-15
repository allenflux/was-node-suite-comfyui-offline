# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Create Grid Image` · Menu `WAS Suite/Image/Process`

![Create Grid Image · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_path` | `STRING` | Text |
| Required | `pattern_glob` | `STRING` | Text |
| Required | `include_subfolders` | `COMBO` | Dropdown |
| Required | `border_width` | `INT` | 0 to 100 |
| Required | `number_of_columns` | `INT` | 1 to 24 |
| Required | `max_cell_size` | `INT` | 32 to 1280 |
| Required | `border_red` | `INT` | 0 to 255 |
| Required | `border_green` | `INT` | 0 to 255 |
| Required | `border_blue` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-102"></a>

### Create Grid Image from Batch

Workflow ID `Create Grid Image from Batch` · Menu `WAS Suite/Image/Process`

![Create Grid Image from Batch · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `border_width` | `INT` | 0 to 100 |
| Required | `number_of_columns` | `INT` | 1 to 24 |
| Required | `max_cell_size` | `INT` | 32 to 2048 |
| Required | `border_red` | `INT` | 0 to 255 |
| Required | `border_green` | `INT` | 0 to 255 |
| Required | `border_blue` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-103"></a>

### Image Crop Face

Workflow ID `Image Crop Face` · Menu `WAS Suite/Image/Process`

![Image Crop Face · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_padding_factor` | `FLOAT` | 0.0 to 2.0 |
| Required | `cascade_xml` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-104"></a>

### Image Crop Location

Workflow ID `Image Crop Location` · Menu `WAS Suite/Image/Process`

![Image Crop Location · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `top` | `INT` | 0 to 10000000 |
| Required | `left` | `INT` | 0 to 10000000 |
| Required | `right` | `INT` | 0 to 10000000 |
| Required | `bottom` | `INT` | 0 to 10000000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-105"></a>

### Image Crop Square Location

Workflow ID `Image Crop Square Location` · Menu `WAS Suite/Image/Process`

![Image Crop Square Location · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `x` | `INT` | 0 to 24576 |
| Required | `y` | `INT` | 0 to 24576 |
| Required | `size` | `INT` | 5 to 4096 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `CROP_DATA` | `CROP_DATA` | — |

<a name="node-106"></a>

### Image Mix RGB Channels

Workflow ID `Image Mix RGB Channels` · Menu `WAS Suite/Image/Process`

![Image Mix RGB Channels · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `red_channel` | `IMAGE` | Image batch |
| Required | `green_channel` | `IMAGE` | Image batch |
| Required | `blue_channel` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-107"></a>

### Image Paste Crop

Workflow ID `Image Paste Crop` · Menu `WAS Suite/Image/Process`

![Image Paste Crop · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_image` | `IMAGE` | Image batch |
| Required | `crop_data` | `CROP_DATA` | — |
| Required | `crop_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_sharpening` | `INT` | 0 to 3 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `IMAGE` | Image batch |

<a name="node-108"></a>

### Image Paste Crop by Location

Workflow ID `Image Paste Crop by Location` · Menu `WAS Suite/Image/Process`

![Image Paste Crop by Location · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_image` | `IMAGE` | Image batch |
| Required | `top` | `INT` | 0 to 10000000 |
| Required | `left` | `INT` | 0 to 10000000 |
| Required | `right` | `INT` | 0 to 10000000 |
| Required | `bottom` | `INT` | 0 to 10000000 |
| Required | `crop_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_sharpening` | `INT` | 0 to 3 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `IMAGE` | Image batch |

<a name="node-109"></a>

### Image Paste Face

Workflow ID `Image Paste Face` · Menu `WAS Suite/Image/Process`

![Image Paste Face · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `crop_image` | `IMAGE` | Image batch |
| Required | `crop_data` | `CROP_DATA` | — |
| Required | `crop_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_sharpening` | `INT` | 0 to 3 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK_IMAGE` | `IMAGE` | Image batch |

<a name="node-110"></a>

### Image Pixelate

Workflow ID `Image Pixelate` · Menu `WAS Suite/Image/Process`

![Image Pixelate · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `pixelation_size` | `FLOAT` | 16 to 480 |
| Required | `num_colors` | `FLOAT` | 2 to 256 |
| Required | `init_mode` | `COMBO` | Dropdown |
| Required | `max_iterations` | `FLOAT` | 1 to 256 |
| Required | `dither` | `COMBO` | Dropdown |
| Required | `dither_mode` | `COMBO` | Dropdown |
| Optional | `color_palettes` | `LIST` | Connected input |
| Optional | `color_palette_mode` | `COMBO` | Dropdown |
| Optional | `reverse_palette` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
