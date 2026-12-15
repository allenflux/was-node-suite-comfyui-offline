# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image SSDO (Direct Occlusion)](#node-61) | `Image SSDO (Direct Occlusion)` | 6 / 0 | `IMAGE` |
| [Image Style Filter](#node-62) | `Image Style Filter` | 2 / 0 | `IMAGE` |
| [Image Generate Gradient](#node-63) | `Image Generate Gradient` | 5 / 0 | `IMAGE` |
| [Image Perlin Noise](#node-64) | `Image Perlin Noise` | 6 / 0 | `IMAGE` |
| [Image Perlin Power Fractal](#node-65) | `Image Perlin Power Fractal` | 8 / 0 | `IMAGE` |
| [Image Power Noise](#node-66) | `Image Power Noise` | 6 / 0 | `IMAGE` |
| [Image to Noise](#node-67) | `Image to Noise` | 7 / 0 | `IMAGE` |
| [Image Voronoi Noise Filter](#node-68) | `Image Voronoi Noise Filter` | 5 / 2 | `IMAGE` |
| [CLIPSeg Batch Masking](#node-69) | `CLIPSeg Batch Masking` | 4 / 8 | `IMAGE` · `MASK` |
| [CLIPSeg Masking](#node-70) | `CLIPSeg Masking` | 2 / 1 | `MASK` · `IMAGE` |

<a name="node-61"></a>

### Image SSDO (Direct Occlusion)

Workflow ID `Image SSDO (Direct Occlusion)` · Menu `WAS Suite/Image/Filter`

![Image SSDO (Direct Occlusion) · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `depth_images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 5.0 |
| Required | `radius` | `FLOAT` | 0.01 to 1024 |
| Required | `specular_threshold` | `INT` | 0 to 255 |
| Required | `colored_occlusion` | `COMBO` | Dropdown |
| Output 1 | `composited_images` | `IMAGE` | Image batch |
| Output 2 | `ssdo_images` | `IMAGE` | Image batch |
| Output 3 | `ssdo_image_masks` | `IMAGE` | Image batch |
| Output 4 | `light_source_image_masks` | `IMAGE` | Image batch |

<a name="node-62"></a>

### Image Style Filter

Workflow ID `Image Style Filter` · Menu `WAS Suite/Image/Filter`

![Image Style Filter · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `style` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-63"></a>

### Image Generate Gradient

Workflow ID `Image Generate Gradient` · Menu `WAS Suite/Image/Generate`

![Image Generate Gradient · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `direction` | `COMBO` | `horizontal` / `vertical` |
| Required | `tolerance` | `INT` | 0 to 255 |
| Required | `gradient_stops` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-64"></a>

### Image Perlin Noise

Workflow ID `Image Perlin Noise` · Menu `WAS Suite/Image/Generate/Noise`

![Image Perlin Noise · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 2048 |
| Required | `height` | `INT` | 64 to 2048 |
| Required | `scale` | `INT` | 2 to 2048 |
| Required | `octaves` | `INT` | 0 to 8 |
| Required | `persistence` | `FLOAT` | 0.01 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-65"></a>

### Image Perlin Power Fractal

Workflow ID `Image Perlin Power Fractal` · Menu `WAS Suite/Image/Generate/Noise`

![Image Perlin Power Fractal · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 8192 |
| Required | `height` | `INT` | 64 to 8192 |
| Required | `scale` | `INT` | 2 to 2048 |
| Required | `octaves` | `INT` | 0 to 8 |
| Required | `persistence` | `FLOAT` | 0.01 to 100.0 |
| Required | `lacunarity` | `FLOAT` | 0.01 to 100.0 |
| Required | `exponent` | `FLOAT` | 0.01 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-66"></a>

### Image Power Noise

Workflow ID `Image Power Noise` · Menu `WAS Suite/Image/Generate/Noise`

![Image Power Noise · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `frequency` | `FLOAT` | 0.0 to 10.0 |
| Required | `attenuation` | `FLOAT` | 0.0 to 10.0 |
| Required | `noise_type` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-67"></a>

### Image to Noise

Workflow ID `Image to Noise` · Menu `WAS Suite/Image/Generate/Noise`

![Image to Noise · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `num_colors` | `INT` | 2 to 256 |
| Required | `black_mix` | `INT` | 0 to 20 |
| Required | `gaussian_mix` | `FLOAT` | 0 to 1024 |
| Required | `brightness` | `FLOAT` | 0.0 to 2.0 |
| Required | `output_mode` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-68"></a>

### Image Voronoi Noise Filter

Workflow ID `Image Voronoi Noise Filter` · Menu `WAS Suite/Image/Generate/Noise`

![Image Voronoi Noise Filter · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 4096 |
| Required | `height` | `INT` | 64 to 4096 |
| Required | `density` | `INT` | 10 to 256 |
| Required | `modulator` | `INT` | 0 to 8 |
| Required | `seed` | `INT` | Integer |
| Optional | `flat` | `COMBO` | Dropdown |
| Optional | `RGB_output` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-69"></a>

### CLIPSeg Batch Masking

Workflow ID `CLIPSeg Batch Masking` · Menu `WAS Suite/Image/Masking`

![CLIPSeg Batch Masking · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `text_a` | `STRING` | Text |
| Required | `text_b` | `STRING` | Text |
| Optional | `image_c` | `IMAGE` | Image batch |
| Optional | `image_d` | `IMAGE` | Image batch |
| Optional | `image_e` | `IMAGE` | Image batch |
| Optional | `image_f` | `IMAGE` | Image batch |
| Optional | `text_c` | `STRING` | Text |
| Optional | `text_d` | `STRING` | Text |
| Optional | `text_e` | `STRING` | Text |
| Optional | `text_f` | `STRING` | Text |
| Output 1 | `IMAGES_BATCH` | `IMAGE` | Image batch |
| Output 2 | `MASKS_BATCH` | `MASK` | Mask |
| Output 3 | `MASK_IMAGES_BATCH` | `IMAGE` | Image batch |

<a name="node-70"></a>

### CLIPSeg Masking

Workflow ID `CLIPSeg Masking` · Menu `WAS Suite/Image/Masking`

![CLIPSeg Masking · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Optional | `clipseg_model` | `CLIPSEG_MODEL` | — |
| Output 1 | `MASK` | `MASK` | Mask |
| Output 2 | `MASK_IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
