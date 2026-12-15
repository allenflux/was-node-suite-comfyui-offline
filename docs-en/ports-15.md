# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Diffusers Model Loader](#node-141) | `Diffusers Model Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Boolean To Text](#node-142) | `Boolean To Text` | 1 / 0 | `STRING` |
| [CLIP Input Switch](#node-143) | `CLIP Input Switch` | 3 / 0 | `CLIP` |
| [CLIP Vision Input Switch](#node-144) | `CLIP Vision Input Switch` | 3 / 0 | `CLIP_VISION` |
| [Conditioning Input Switch](#node-145) | `Conditioning Input Switch` | 3 / 0 | `CONDITIONING` |
| [Control Net Model Input Switch](#node-146) | `Control Net Model Input Switch` | 3 / 0 | `CONTROL_NET` |
| [Image Aspect Ratio](#node-147) | `Image Aspect Ratio` | 0 / 3 | `NUMBER` · `FLOAT` · `STRING` |
| [Image Input Switch](#node-148) | `Image Input Switch` | 3 / 0 | `IMAGE` |
| [Latent Input Switch](#node-149) | `Latent Input Switch` | 3 / 0 | `LATENT` |
| [Logic Boolean](#node-150) | `Logic Boolean` | 1 / 0 | `BOOLEAN` · `NUMBER` · `INT` … |

<a name="node-141"></a>

### Diffusers Model Loader

Workflow ID `Diffusers Model Loader` · Menu `WAS Suite/Loaders/Advanced`

![Diffusers Model Loader · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_path` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |
| Output 4 | `NAME_STRING` | `STRING` | Text |

<a name="node-142"></a>

### Boolean To Text

Workflow ID `Boolean To Text` · Menu `WAS Suite/Logic`

![Boolean To Text · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-143"></a>

### CLIP Input Switch

Workflow ID `CLIP Input Switch` · Menu `WAS Suite/Logic`

![CLIP Input Switch · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_a` | `CLIP` | Text encoder |
| Required | `clip_b` | `CLIP` | Text encoder |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-144"></a>

### CLIP Vision Input Switch

Workflow ID `CLIP Vision Input Switch` · Menu `WAS Suite/Logic`

![CLIP Vision Input Switch · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision_a` | `CLIP_VISION` | — |
| Required | `clip_vision_b` | `CLIP_VISION` | — |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `CLIP_VISION` | `CLIP_VISION` | — |

<a name="node-145"></a>

### Conditioning Input Switch

Workflow ID `Conditioning Input Switch` · Menu `WAS Suite/Logic`

![Conditioning Input Switch · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_a` | `CONDITIONING` | Conditioning |
| Required | `conditioning_b` | `CONDITIONING` | Conditioning |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-146"></a>

### Control Net Model Input Switch

Workflow ID `Control Net Model Input Switch` · Menu `WAS Suite/Logic`

![Control Net Model Input Switch · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `control_net_a` | `CONTROL_NET` | ControlNet |
| Required | `control_net_b` | `CONTROL_NET` | ControlNet |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-147"></a>

### Image Aspect Ratio

Workflow ID `Image Aspect Ratio` · Menu `WAS Suite/Logic`

![Image Aspect Ratio · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `width` | `NUMBER` | — |
| Optional | `height` | `NUMBER` | — |
| Output 1 | `aspect_number` | `NUMBER` | — |
| Output 2 | `aspect_float` | `FLOAT` | Float |
| Output 3 | `is_landscape_bool` | `NUMBER` | — |
| Output 4 | `aspect_ratio_common` | `STRING` | Text |
| Output 5 | `aspect_type` | `STRING` | Text |

<a name="node-148"></a>

### Image Input Switch

Workflow ID `Image Input Switch` · Menu `WAS Suite/Logic`

![Image Input Switch · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-149"></a>

### Latent Input Switch

Workflow ID `Latent Input Switch` · Menu `WAS Suite/Logic`

![Latent Input Switch · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_a` | `LATENT` | Latent samples |
| Required | `latent_b` | `LATENT` | Latent samples |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-150"></a>

### Logic Boolean

Workflow ID `Logic Boolean` · Menu `WAS Suite/Logic`

![Logic Boolean · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |
| Output 2 | `NUMBER` | `NUMBER` | — |
| Output 3 | `INT` | `INT` | Integer |
| Output 4 | `FLOAT` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
