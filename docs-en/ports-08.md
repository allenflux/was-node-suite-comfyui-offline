# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Convert Masks to Images` · Menu `WAS Suite/Image/Masking`

![Convert Masks to Images · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `IMAGES` | `IMAGE` | Image batch |

<a name="node-72"></a>

### Image to Latent Mask

Workflow ID `Image to Latent Mask` · Menu `WAS Suite/Image/Masking`

![Image to Latent Mask · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-73"></a>

### Mask Arbitrary Region

Workflow ID `Mask Arbitrary Region` · Menu `WAS Suite/Image/Masking`

![Mask Arbitrary Region · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `size` | `INT` | 1 to 4096 |
| Required | `threshold` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-74"></a>

### Mask Batch

Workflow ID `Mask Batch` · Menu `WAS Suite/Image/Masking`

![Mask Batch · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `masks_a` | `MASK` | Mask |
| Optional | `masks_b` | `MASK` | Mask |
| Optional | `masks_c` | `MASK` | Mask |
| Optional | `masks_d` | `MASK` | Mask |
| Output 1 | `masks` | `MASK` | Mask |

<a name="node-75"></a>

### Mask Batch to Mask

Workflow ID `Mask Batch to Mask` · Menu `WAS Suite/Image/Masking`

![Mask Batch to Mask · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `batch_number` | `INT` | 0 to 64 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-76"></a>

### Mask Ceiling Region

Workflow ID `Mask Ceiling Region` · Menu `WAS Suite/Image/Masking`

![Mask Ceiling Region · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-77"></a>

### Mask Crop Dominant Region

Workflow ID `Mask Crop Dominant Region` · Menu `WAS Suite/Image/Masking`

![Mask Crop Dominant Region · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `padding` | `INT` | 0 to 4096 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-78"></a>

### Mask Crop Minority Region

Workflow ID `Mask Crop Minority Region` · Menu `WAS Suite/Image/Masking`

![Mask Crop Minority Region · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `padding` | `INT` | 0 to 4096 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-79"></a>

### Mask Crop Region

Workflow ID `Mask Crop Region` · Menu `WAS Suite/Image/Masking`

![Mask Crop Region · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `padding` | `INT` | 0 to 4096 |
| Required | `region_type` | `COMBO` | Dropdown |
| Output 1 | `cropped_mask` | `MASK` | Mask |
| Output 2 | `crop_data` | `CROP_DATA` | — |
| Output 3 | `top_int` | `INT` | Integer |
| Output 4 | `left_int` | `INT` | Integer |
| Output 5 | `right_int` | `INT` | Integer |
| Output 6 | `bottom_int` | `INT` | Integer |
| Output 7 | `width_int` | `INT` | Integer |
| Output 8 | `height_int` | `INT` | Integer |

<a name="node-80"></a>

### Mask Dilate Region

Workflow ID `Mask Dilate Region` · Menu `WAS Suite/Image/Masking`

![Mask Dilate Region · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `iterations` | `INT` | 1 to 64 |
| Output 1 | `MASKS` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
