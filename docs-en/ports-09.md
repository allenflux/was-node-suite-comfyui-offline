# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Mask Dominant Region` · Menu `WAS Suite/Image/Masking`

![Mask Dominant Region · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `threshold` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-82"></a>

### Mask Erode Region

Workflow ID `Mask Erode Region` · Menu `WAS Suite/Image/Masking`

![Mask Erode Region · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `iterations` | `INT` | 1 to 64 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-83"></a>

### Mask Fill Holes

Workflow ID `Mask Fill Holes` · Menu `WAS Suite/Image/Masking`

![Mask Fill Holes · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-84"></a>

### Mask Floor Region

Workflow ID `Mask Floor Region` · Menu `WAS Suite/Image/Masking`

![Mask Floor Region · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-85"></a>

### Mask Gaussian Region

Workflow ID `Mask Gaussian Region` · Menu `WAS Suite/Image/Masking`

![Mask Gaussian Region · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `radius` | `FLOAT` | 0.0 to 1024 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-86"></a>

### Mask Invert

Workflow ID `Mask Invert` · Menu `WAS Suite/Image/Masking`

![Mask Invert · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-87"></a>

### Mask Minority Region

Workflow ID `Mask Minority Region` · Menu `WAS Suite/Image/Masking`

![Mask Minority Region · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `threshold` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-88"></a>

### Mask Paste Region

Workflow ID `Mask Paste Region` · Menu `WAS Suite/Image/Masking`

![Mask Paste Region · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `crop_mask` | `MASK` | Mask |
| Required | `crop_data` | `CROP_DATA` | — |
| Required | `crop_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_sharpening` | `INT` | 0 to 3 |
| Output 1 | `RESULT_MASK` | `MASK` | Mask |
| Output 2 | `CROP_MASK` | `MASK` | Mask |

<a name="node-89"></a>

### Mask Rect Area

Workflow ID `Mask Rect Area` · Menu `WAS Suite/Image/Masking`

![Mask Rect Area · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 100 |
| Required | `y` | `INT` | 0 to 100 |
| Required | `width` | `INT` | 0 to 100 |
| Required | `height` | `INT` | 0 to 100 |
| Required | `blur_radius` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-90"></a>

### Mask Rect Area (Advanced)

Workflow ID `Mask Rect Area (Advanced)` · Menu `WAS Suite/Image/Masking`

![Mask Rect Area (Advanced) · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 4096 |
| Required | `y` | `INT` | 0 to 4096 |
| Required | `width` | `INT` | 0 to 4096 |
| Required | `height` | `INT` | 0 to 4096 |
| Required | `image_width` | `INT` | 64 to 4096 |
| Required | `image_height` | `INT` | 64 to 4096 |
| Required | `blur_radius` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
