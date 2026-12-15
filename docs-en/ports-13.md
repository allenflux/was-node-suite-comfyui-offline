# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Resize](#node-121) | `Image Resize` | 7 / 0 | `IMAGE` |
| [Image Rotate](#node-122) | `Image Rotate` | 4 / 0 | `IMAGE` |
| [Image Stitch](#node-123) | `Image Stitch` | 4 / 0 | `IMAGE` |
| [Image Transpose](#node-124) | `Image Transpose` | 8 / 0 | `IMAGE` |
| [Integer place counter](#node-125) | `Integer place counter` | 1 / 0 | `INT` |
| [Blend Latents](#node-126) | `Blend Latents` | 4 / 0 | `LATENT` |
| [Latent Batch](#node-127) | `Latent Batch` | 0 / 4 | `LATENT` |
| [Latent Noise Injection](#node-128) | `Latent Noise Injection` | 2 / 0 | `LATENT` |
| [Latent Upscale by Factor (WAS)](#node-129) | `Latent Upscale by Factor (WAS)` | 4 / 0 | `LATENT` |
| [Tensor Batch to Image](#node-130) | `Tensor Batch to Image` | 2 / 0 | `IMAGE` |

<a name="node-121"></a>

### Image Resize

Workflow ID `Image Resize` · Menu `WAS Suite/Image/Transform`

![Image Resize · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `rescale` / `resize` |
| Required | `supersample` | `COMBO` | Dropdown |
| Required | `resampling` | `COMBO` | Dropdown |
| Required | `rescale_factor` | `FLOAT` | 0.01 to 16.0 |
| Required | `resize_width` | `INT` | 1 to 48000 |
| Required | `resize_height` | `INT` | 1 to 48000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-122"></a>

### Image Rotate

Workflow ID `Image Rotate` · Menu `WAS Suite/Image/Transform`

![Image Rotate · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `transpose` / `internal` |
| Required | `rotation` | `INT` | 0 to 360 |
| Required | `sampler` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-123"></a>

### Image Stitch

Workflow ID `Image Stitch` · Menu `WAS Suite/Image/Transform`

![Image Stitch · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `stitch` | `COMBO` | Dropdown |
| Required | `feathering` | `INT` | 0 to 2048 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-124"></a>

### Image Transpose

Workflow ID `Image Transpose` · Menu `WAS Suite/Image/Transform`

![Image Transpose · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `image_overlay` | `IMAGE` | Image batch |
| Required | `width` | `INT` | -48000 to 48000 |
| Required | `height` | `INT` | -48000 to 48000 |
| Required | `X` | `INT` | -48000 to 48000 |
| Required | `Y` | `INT` | -48000 to 48000 |
| Required | `rotation` | `INT` | -360 to 360 |
| Required | `feathering` | `INT` | 0 to 4096 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-125"></a>

### Integer place counter

Workflow ID `Integer place counter` · Menu `WAS Suite/Integer`

![Integer place counter · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `int_input` | `INT` | 0 to 10000000 |
| Output 1 | `INT_PLACES` | `INT` | Integer |

<a name="node-126"></a>

### Blend Latents

Workflow ID `Blend Latents` · Menu `WAS Suite/Latent`

![Blend Latents · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_a` | `LATENT` | Latent samples |
| Required | `latent_b` | `LATENT` | Latent samples |
| Required | `operation` | `COMBO` | Dropdown |
| Required | `blend` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-127"></a>

### Latent Batch

Workflow ID `Latent Batch` · Menu `WAS Suite/Latent`

![Latent Batch · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `latent_a` | `LATENT` | Latent samples |
| Optional | `latent_b` | `LATENT` | Latent samples |
| Optional | `latent_c` | `LATENT` | Latent samples |
| Optional | `latent_d` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-128"></a>

### Latent Noise Injection

Workflow ID `Latent Noise Injection` · Menu `WAS Suite/Latent/Generate`

![Latent Noise Injection · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `noise_std` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-129"></a>

### Latent Upscale by Factor (WAS)

Workflow ID `Latent Upscale by Factor (WAS)` · Menu `WAS Suite/Latent/Transform`

![Latent Upscale by Factor (WAS) · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `mode` | `COMBO` | `area` / `bicubic` / `bilinear` / `nearest` |
| Required | `factor` | `FLOAT` | 0.1 to 8.0 |
| Required | `align` | `COMBO` | Dropdown |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-130"></a>

### Tensor Batch to Image

Workflow ID `Tensor Batch to Image` · Menu `WAS Suite/Latent/Transform`

![Tensor Batch to Image · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_batch` | `IMAGE` | Image batch |
| Required | `batch_image_number` | `INT` | 0 to 64 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
