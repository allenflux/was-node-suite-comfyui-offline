# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Bounded Image Blend with Mask](#node-41) | `Bounded Image Blend with Mask` | 6 / 0 | `IMAGE` |
| [Bounded Image Crop](#node-42) | `Bounded Image Crop` | 2 / 0 | `IMAGE` |
| [Bounded Image Crop with Mask](#node-43) | `Bounded Image Crop with Mask` | 6 / 1 | `IMAGE` · `IMAGE_BOUNDS` |
| [Image Bounds](#node-44) | `Image Bounds` | 1 / 0 | `IMAGE_BOUNDS` |
| [Inset Image Bounds](#node-45) | `Inset Image Bounds` | 5 / 0 | `IMAGE_BOUNDS` |
| [Image Bloom Filter](#node-46) | `Image Bloom Filter` | 3 / 0 | `IMAGE` |
| [Image Canny Filter](#node-47) | `Image Canny Filter` | 4 / 0 | `IMAGE` |
| [Image Chromatic Aberration](#node-48) | `Image Chromatic Aberration` | 6 / 0 | `IMAGE` |
| [Image Dragan Photography Filter](#node-49) | `Image Dragan Photography Filter` | 9 / 0 | `IMAGE` |
| [Image Edge Detection Filter](#node-50) | `Image Edge Detection Filter` | 2 / 0 | `IMAGE` |

<a name="node-41"></a>

### Bounded Image Blend with Mask

Workflow ID `Bounded Image Blend with Mask` · Menu `WAS Suite/Image/Bound`

![Bounded Image Blend with Mask · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target` | `IMAGE` | Image batch |
| Required | `target_mask` | `MASK` | Mask |
| Required | `target_bounds` | `IMAGE_BOUNDS` | — |
| Required | `source` | `IMAGE` | Image batch |
| Required | `blend_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `feathering` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-42"></a>

### Bounded Image Crop

Workflow ID `Bounded Image Crop` · Menu `WAS Suite/Image/Bound`

![Bounded Image Crop · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `image_bounds` | `IMAGE_BOUNDS` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-43"></a>

### Bounded Image Crop with Mask

Workflow ID `Bounded Image Crop with Mask` · Menu `WAS Suite/Image/Bound`

![Bounded Image Crop with Mask · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `padding_left` | `INT` | Integer |
| Required | `padding_right` | `INT` | Integer |
| Required | `padding_top` | `INT` | Integer |
| Required | `padding_bottom` | `INT` | Integer |
| Optional | `return_list` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-44"></a>

### Image Bounds

Workflow ID `Image Bounds` · Menu `WAS Suite/Image/Bound`

![Image Bounds · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-45"></a>

### Inset Image Bounds

Workflow ID `Inset Image Bounds` · Menu `WAS Suite/Image/Bound`

![Inset Image Bounds · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_bounds` | `IMAGE_BOUNDS` | — |
| Required | `inset_left` | `INT` | Integer |
| Required | `inset_right` | `INT` | Integer |
| Required | `inset_top` | `INT` | Integer |
| Required | `inset_bottom` | `INT` | Integer |
| Output 1 | `IMAGE_BOUNDS` | `IMAGE_BOUNDS` | — |

<a name="node-46"></a>

### Image Bloom Filter

Workflow ID `Image Bloom Filter` · Menu `WAS Suite/Image/Filter`

![Image Bloom Filter · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `radius` | `FLOAT` | 0.0 to 1024 |
| Required | `intensity` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-47"></a>

### Image Canny Filter

Workflow ID `Image Canny Filter` · Menu `WAS Suite/Image/Filter`

![Image Canny Filter · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `enable_threshold` | `COMBO` | Dropdown |
| Required | `threshold_low` | `FLOAT` | 0.0 to 1.0 |
| Required | `threshold_high` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-48"></a>

### Image Chromatic Aberration

Workflow ID `Image Chromatic Aberration` · Menu `WAS Suite/Image/Filter`

![Image Chromatic Aberration · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `red_offset` | `INT` | -255 to 255 |
| Required | `green_offset` | `INT` | -255 to 255 |
| Required | `blue_offset` | `INT` | -255 to 255 |
| Required | `intensity` | `FLOAT` | 0.0 to 1.0 |
| Required | `fade_radius` | `INT` | 0 to 1024 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-49"></a>

### Image Dragan Photography Filter

Workflow ID `Image Dragan Photography Filter` · Menu `WAS Suite/Image/Filter`

![Image Dragan Photography Filter · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `saturation` | `FLOAT` | 0.0 to 16.0 |
| Required | `contrast` | `FLOAT` | 0.0 to 16.0 |
| Required | `brightness` | `FLOAT` | 0.0 to 16.0 |
| Required | `sharpness` | `FLOAT` | 0.0 to 6.0 |
| Required | `highpass_radius` | `FLOAT` | 0.0 to 255.0 |
| Required | `highpass_samples` | `INT` | 0 to 6.0 |
| Required | `highpass_strength` | `FLOAT` | 0.0 to 3.0 |
| Required | `colorize` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-50"></a>

### Image Edge Detection Filter

Workflow ID `Image Edge Detection Filter` · Menu `WAS Suite/Image/Filter`

![Image Edge Detection Filter · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `normal` / `laplacian` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
