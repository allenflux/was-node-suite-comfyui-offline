# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Remove Background (Alpha)](#node-111) | `Image Remove Background (Alpha)` | 4 / 0 | `IMAGE` |
| [Image Remove Color](#node-112) | `Image Remove Color` | 8 / 0 | `IMAGE` |
| [Image Seamless Texture](#node-113) | `Image Seamless Texture` | 4 / 0 | `IMAGE` |
| [Image Select Channel](#node-114) | `Image Select Channel` | 2 / 0 | `IMAGE` |
| [Image Select Color](#node-115) | `Image Select Color` | 5 / 0 | `IMAGE` |
| [Image Threshold](#node-116) | `Image Threshold` | 2 / 0 | `IMAGE` |
| [Image Tiled](#node-117) | `Image Tiled` | 2 / 0 | `IMAGE` |
| [Image Displacement Warp](#node-118) | `Image Displacement Warp` | 3 / 0 | `IMAGE` |
| [Image Flip](#node-119) | `Image Flip` | 2 / 0 | `IMAGE` |
| [Image Padding](#node-120) | `Image Padding` | 7 / 0 | `IMAGE` |

<a name="node-111"></a>

### Image Remove Background (Alpha)

Workflow ID `Image Remove Background (Alpha)` · Menu `WAS Suite/Image/Process`

![Image Remove Background (Alpha) · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `background` / `foreground` |
| Required | `threshold` | `INT` | 0 to 255 |
| Required | `threshold_tolerance` | `INT` | 1 to 24 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-112"></a>

### Image Remove Color

Workflow ID `Image Remove Color` · Menu `WAS Suite/Image/Process`

![Image Remove Color · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `target_red` | `INT` | 0 to 255 |
| Required | `target_green` | `INT` | 0 to 255 |
| Required | `target_blue` | `INT` | 0 to 255 |
| Required | `replace_red` | `INT` | 0 to 255 |
| Required | `replace_green` | `INT` | 0 to 255 |
| Required | `replace_blue` | `INT` | 0 to 255 |
| Required | `clip_threshold` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-113"></a>

### Image Seamless Texture

Workflow ID `Image Seamless Texture` · Menu `WAS Suite/Image/Process`

![Image Seamless Texture · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `tiled` | `COMBO` | Dropdown |
| Required | `tiles` | `INT` | 2 to 6 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-114"></a>

### Image Select Channel

Workflow ID `Image Select Channel` · Menu `WAS Suite/Image/Process`

![Image Select Channel · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `channel` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-115"></a>

### Image Select Color

Workflow ID `Image Select Color` · Menu `WAS Suite/Image/Process`

![Image Select Color · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `red` | `INT` | 0.0 to 255.0 |
| Required | `green` | `INT` | 0.0 to 255.0 |
| Required | `blue` | `INT` | 0.0 to 255.0 |
| Required | `variance` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-116"></a>

### Image Threshold

Workflow ID `Image Threshold` · Menu `WAS Suite/Image/Process`

![Image Threshold · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-117"></a>

### Image Tiled

Workflow ID `Image Tiled` · Menu `WAS Suite/Image/Process`

![Image Tiled · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `num_tiles` | `INT` | 2 to 64 |
| Output 1 | `IMAGES` | `IMAGE` | Image batch |

<a name="node-118"></a>

### Image Displacement Warp

Workflow ID `Image Displacement Warp` · Menu `WAS Suite/Image/Transform`

![Image Displacement Warp · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `displacement_maps` | `IMAGE` | Image batch |
| Required | `amplitude` | `FLOAT` | -4096 to 4096 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-119"></a>

### Image Flip

Workflow ID `Image Flip` · Menu `WAS Suite/Image/Transform`

![Image Flip · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `horizontal` / `vertical` |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-120"></a>

### Image Padding

Workflow ID `Image Padding` · Menu `WAS Suite/Image/Transform`

![Image Padding · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `feathering` | `INT` | 0 to 2048 |
| Required | `feather_second_pass` | `COMBO` | Dropdown |
| Required | `left_padding` | `INT` | 8 to 48000 |
| Required | `right_padding` | `INT` | 8 to 48000 |
| Required | `top_padding` | `INT` | 8 to 48000 |
| Required | `bottom_padding` | `INT` | 8 to 48000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
