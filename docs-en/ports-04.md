# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Rembg (Remove Background)](#node-31) | `Image Rembg (Remove Background)` | 10 / 0 | `IMAGE` |
| [MiDaS Depth Approximation](#node-32) | `MiDaS Depth Approximation` | 4 / 1 | `IMAGE` |
| [MiDaS Mask Image](#node-33) | `MiDaS Mask Image` | 12 / 0 | `IMAGE` |
| [Image Levels Adjustment](#node-34) | `Image Levels Adjustment` | 4 / 0 | `IMAGE` |
| [Image Rotate Hue](#node-35) | `Image Rotate Hue` | 2 / 0 | `IMAGE` |
| [Image Shadows and Highlights](#node-36) | `Image Shadows and Highlights` | 8 / 0 | `IMAGE` |
| [Image Analyze](#node-37) | `Image Analyze` | 2 / 0 | `IMAGE` |
| [Image Color Palette](#node-38) | `Image Color Palette` | 3 / 0 | `IMAGE` · `LIST` |
| [Image to Seed](#node-39) | `Image to Seed` | 1 / 0 | `INT` |
| [Bounded Image Blend](#node-40) | `Bounded Image Blend` | 5 / 0 | `IMAGE` |

<a name="node-31"></a>

### Image Rembg (Remove Background)

Workflow ID `Image Rembg (Remove Background)` · Menu `WAS Suite/Image/AI`

![Image Rembg (Remove Background) · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `transparency` | `BOOLEAN` | Boolean |
| Required | `model` | `COMBO` | Dropdown |
| Required | `post_processing` | `BOOLEAN` | Boolean |
| Required | `only_mask` | `BOOLEAN` | Boolean |
| Required | `alpha_matting` | `BOOLEAN` | Boolean |
| Required | `alpha_matting_foreground_threshold` | `INT` | 0 to 255 |
| Required | `alpha_matting_background_threshold` | `INT` | 0 to 255 |
| Required | `alpha_matting_erode_size` | `INT` | 0 to 255 |
| Required | `background_color` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-32"></a>

### MiDaS Depth Approximation

Workflow ID `MiDaS Depth Approximation` · Menu `WAS Suite/Image/AI`

![MiDaS Depth Approximation · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `use_cpu` | `COMBO` | Dropdown |
| Required | `midas_type` | `COMBO` | Dropdown |
| Required | `invert_depth` | `COMBO` | Dropdown |
| Optional | `midas_model` | `MIDAS_MODEL` | — |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-33"></a>

### MiDaS Mask Image

Workflow ID `MiDaS Mask Image` · Menu `WAS Suite/Image/AI`

![MiDaS Mask Image · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `use_cpu` | `COMBO` | Dropdown |
| Required | `midas_model` | `COMBO` | Dropdown |
| Required | `remove` | `COMBO` | Dropdown |
| Required | `threshold` | `COMBO` | Dropdown |
| Required | `threshold_low` | `FLOAT` | 0 to 255 |
| Required | `threshold_mid` | `FLOAT` | 0 to 255 |
| Required | `threshold_high` | `FLOAT` | 0 to 255 |
| Required | `smoothing` | `FLOAT` | 0.0 to 16.0 |
| Required | `background_red` | `INT` | 0 to 255 |
| Required | `background_green` | `INT` | 0 to 255 |
| Required | `background_blue` | `INT` | 0 to 255 |
| Output 1 | `RESULT` | `IMAGE` | Image batch |
| Output 2 | `DEPTH` | `IMAGE` | Image batch |

<a name="node-34"></a>

### Image Levels Adjustment

Workflow ID `Image Levels Adjustment` · Menu `WAS Suite/Image/Adjustment`

![Image Levels Adjustment · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `black_level` | `FLOAT` | 0.0 to 255.0 |
| Required | `mid_level` | `FLOAT` | 0.0 to 255.0 |
| Required | `white_level` | `FLOAT` | 0.0 to 255.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-35"></a>

### Image Rotate Hue

Workflow ID `Image Rotate Hue` · Menu `WAS Suite/Image/Adjustment`

![Image Rotate Hue · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `hue_shift` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-36"></a>

### Image Shadows and Highlights

Workflow ID `Image Shadows and Highlights` · Menu `WAS Suite/Image/Adjustment`

![Image Shadows and Highlights · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `shadow_threshold` | `FLOAT` | 0.0 to 255.0 |
| Required | `shadow_factor` | `FLOAT` | -12.0 to 12.0 |
| Required | `shadow_smoothing` | `FLOAT` | -255.0 to 255.0 |
| Required | `highlight_threshold` | `FLOAT` | 0.0 to 255.0 |
| Required | `highlight_factor` | `FLOAT` | -12.0 to 12.0 |
| Required | `highlight_smoothing` | `FLOAT` | -255.0 to 255.0 |
| Required | `simplify_isolation` | `FLOAT` | -255.0 to 255.0 |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `shadow_map` | `IMAGE` | Image batch |
| Output 3 | `highlight_map` | `IMAGE` | Image batch |

<a name="node-37"></a>

### Image Analyze

Workflow ID `Image Analyze` · Menu `WAS Suite/Image/Analyze`

![Image Analyze · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `Black White Levels` / `RGB Levels` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-38"></a>

### Image Color Palette

Workflow ID `Image Color Palette` · Menu `WAS Suite/Image/Analyze`

![Image Color Palette · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `colors` | `INT` | 8 to 256 |
| Required | `mode` | `COMBO` | `Chart` / `back_to_back` |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `color_palettes` | `LIST` | — |

<a name="node-39"></a>

### Image to Seed

Workflow ID `Image to Seed` · Menu `WAS Suite/Image/Analyze`

![Image to Seed · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `INT` | `INT` | List |

<a name="node-40"></a>

### Bounded Image Blend

Workflow ID `Bounded Image Blend` · Menu `WAS Suite/Image/Bound`

![Bounded Image Blend · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `target` | `IMAGE` | Image batch |
| Required | `target_bounds` | `IMAGE_BOUNDS` | — |
| Required | `source` | `IMAGE` | Image batch |
| Required | `blend_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `feathering` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
