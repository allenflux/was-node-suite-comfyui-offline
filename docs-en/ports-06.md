# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image fDOF Filter](#node-51) | `Image fDOF Filter` | 5 / 0 | `IMAGE` |
| [Image Film Grain](#node-52) | `Image Film Grain` | 5 / 0 | `IMAGE` |
| [Image Filter Adjustments](#node-53) | `Image Filter Adjustments` | 9 / 0 | `IMAGE` |
| [Image Gradient Map](#node-54) | `Image Gradient Map` | 3 / 0 | `IMAGE` |
| [Image High Pass Filter](#node-55) | `Image High Pass Filter` | 5 / 0 | `IMAGE` |
| [Image Lucy Sharpen](#node-56) | `Image Lucy Sharpen` | 3 / 0 | `IMAGE` |
| [Image Median Filter](#node-57) | `Image Median Filter` | 4 / 0 | `IMAGE` |
| [Image Monitor Effects Filter](#node-58) | `Image Monitor Effects Filter` | 4 / 0 | `IMAGE` |
| [Image Nova Filter](#node-59) | `Image Nova Filter` | 3 / 0 | `IMAGE` |
| [Image SSAO (Ambient Occlusion)](#node-60) | `Image SSAO (Ambient Occlusion)` | 8 / 0 | `IMAGE` |

<a name="node-51"></a>

### Image fDOF Filter

Workflow ID `Image fDOF Filter` · Menu `WAS Suite/Image/Filter`

![Image fDOF Filter · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `depth` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `mock` / `gaussian` / `box` |
| Required | `radius` | `INT` | 1 to 128 |
| Required | `samples` | `INT` | 1 to 3 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-52"></a>

### Image Film Grain

Workflow ID `Image Film Grain` · Menu `WAS Suite/Image/Filter`

![Image Film Grain · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `density` | `FLOAT` | 0.01 to 1.0 |
| Required | `intensity` | `FLOAT` | 0.01 to 1.0 |
| Required | `highlights` | `FLOAT` | 0.01 to 255.0 |
| Required | `supersample_factor` | `INT` | 1 to 8 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-53"></a>

### Image Filter Adjustments

Workflow ID `Image Filter Adjustments` · Menu `WAS Suite/Image/Filter`

![Image Filter Adjustments · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `brightness` | `FLOAT` | -1.0 to 1.0 |
| Required | `contrast` | `FLOAT` | -1.0 to 2.0 |
| Required | `saturation` | `FLOAT` | 0.0 to 5.0 |
| Required | `sharpness` | `FLOAT` | -5.0 to 5.0 |
| Required | `blur` | `INT` | 0 to 16 |
| Required | `gaussian_blur` | `FLOAT` | 0.0 to 1024.0 |
| Required | `edge_enhance` | `FLOAT` | 0.0 to 1.0 |
| Required | `detail_enhance` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-54"></a>

### Image Gradient Map

Workflow ID `Image Gradient Map` · Menu `WAS Suite/Image/Filter`

![Image Gradient Map · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `gradient_image` | `IMAGE` | Image batch |
| Required | `flip_left_right` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-55"></a>

### Image High Pass Filter

Workflow ID `Image High Pass Filter` · Menu `WAS Suite/Image/Filter`

![Image High Pass Filter · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `radius` | `INT` | 1 to 500 |
| Required | `strength` | `FLOAT` | 0.0 to 255.0 |
| Required | `color_output` | `COMBO` | Dropdown |
| Required | `neutral_background` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-56"></a>

### Image Lucy Sharpen

Workflow ID `Image Lucy Sharpen` · Menu `WAS Suite/Image/Filter`

![Image Lucy Sharpen · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `iterations` | `INT` | 1 to 12 |
| Required | `kernel_size` | `INT` | 1 to 16 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-57"></a>

### Image Median Filter

Workflow ID `Image Median Filter` · Menu `WAS Suite/Image/Filter`

![Image Median Filter · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `diameter` | `INT` | 0.1 to 255 |
| Required | `sigma_color` | `FLOAT` | -255.0 to 255.0 |
| Required | `sigma_space` | `FLOAT` | -255.0 to 255.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-58"></a>

### Image Monitor Effects Filter

Workflow ID `Image Monitor Effects Filter` · Menu `WAS Suite/Image/Filter`

![Image Monitor Effects Filter · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `Digital Distortion` / `Signal Distortion` / `TV Distortion` |
| Required | `amplitude` | `INT` | 1 to 255 |
| Required | `offset` | `INT` | 1 to 255 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-59"></a>

### Image Nova Filter

Workflow ID `Image Nova Filter` · Menu `WAS Suite/Image/Filter`

![Image Nova Filter · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `amplitude` | `FLOAT` | 0.0 to 1.0 |
| Required | `frequency` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-60"></a>

### Image SSAO (Ambient Occlusion)

Workflow ID `Image SSAO (Ambient Occlusion)` · Menu `WAS Suite/Image/Filter`

![Image SSAO (Ambient Occlusion) · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `depth_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 5.0 |
| Required | `radius` | `FLOAT` | 0.01 to 1024 |
| Required | `ao_blur` | `FLOAT` | 0.01 to 1024 |
| Required | `specular_threshold` | `INT` | 0 to 255 |
| Required | `enable_specular_masking` | `COMBO` | Dropdown |
| Required | `tile_size` | `INT` | 1 to 512 |
| Output 1 | `composited_images` | `IMAGE` | Image batch |
| Output 2 | `ssao_images` | `IMAGE` | Image batch |
| Output 3 | `specular_mask_images` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
