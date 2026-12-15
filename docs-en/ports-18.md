# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Size to Number](#node-171) | `Image Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Latent Size to Number](#node-172) | `Latent Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Operation](#node-173) | `Number Operation` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number to Float](#node-174) | `Number to Float` | 1 / 0 | `FLOAT` |
| [Number to Int](#node-175) | `Number to Int` | 1 / 0 | `INT` |
| [Number to Seed](#node-176) | `Number to Seed` | 1 / 0 | `SEED` |
| [Number to String](#node-177) | `Number to String` | 1 / 0 | `STRING` |
| [Number to Text](#node-178) | `Number to Text` | 1 / 0 | `STRING` |
| [KSampler (WAS)](#node-179) | `KSampler (WAS)` | 10 / 0 | `LATENT` |
| [KSampler Cycle](#node-180) | `KSampler Cycle` | 18 / 21 | `LATENT` |

<a name="node-171"></a>

### Image Size to Number

Workflow ID `Image Size to Number` · Menu `WAS Suite/Number/Operations`

![Image Size to Number · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `width_num` | `NUMBER` | — |
| Output 2 | `height_num` | `NUMBER` | — |
| Output 3 | `width_float` | `FLOAT` | Float |
| Output 4 | `height_float` | `FLOAT` | Float |
| Output 5 | `width_int` | `INT` | Integer |
| Output 6 | `height_int` | `INT` | Integer |

<a name="node-172"></a>

### Latent Size to Number

Workflow ID `Latent Size to Number` · Menu `WAS Suite/Number/Operations`

![Latent Size to Number · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `tensor_w_num` | `NUMBER` | — |
| Output 2 | `tensor_h_num` | `NUMBER` | — |
| Output 3 | `tensor_w_float` | `FLOAT` | Float |
| Output 4 | `tensor_h_float` | `FLOAT` | Float |
| Output 5 | `tensor_w_int` | `INT` | Integer |
| Output 6 | `tensor_h_int` | `INT` | Integer |

<a name="node-173"></a>

### Number Operation

Workflow ID `Number Operation` · Menu `WAS Suite/Number/Operations`

![Number Operation · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_a` | `NUMBER` | — |
| Required | `number_b` | `NUMBER` | — |
| Required | `operation` | `COMBO` | Dropdown |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-174"></a>

### Number to Float

Workflow ID `Number to Float` · Menu `WAS Suite/Number/Operations`

![Number to Float · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-175"></a>

### Number to Int

Workflow ID `Number to Int` · Menu `WAS Suite/Number/Operations`

![Number to Int · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-176"></a>

### Number to Seed

Workflow ID `Number to Seed` · Menu `WAS Suite/Number/Operations`

![Number to Seed · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Output 1 | `SEED` | `SEED` | — |

<a name="node-177"></a>

### Number to String

Workflow ID `Number to String` · Menu `WAS Suite/Number/Operations`

![Number to String · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-178"></a>

### Number to Text

Workflow ID `Number to Text` · Menu `WAS Suite/Number/Operations`

![Number to Text · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-179"></a>

### KSampler (WAS)

Workflow ID `KSampler (WAS)` · Menu `WAS Suite/Sampling`

![KSampler (WAS) · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seed` | `SEED` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-180"></a>

### KSampler Cycle

Workflow ID `KSampler Cycle` · Menu `WAS Suite/Sampling`

![KSampler Cycle · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `tiled_vae` | `COMBO` | Dropdown |
| Required | `latent_upscale` | `COMBO` | Dropdown |
| Required | `upscale_factor` | `FLOAT` | 0.1 to 8.0 |
| Required | `upscale_cycles` | `INT` | 2 to 12 |
| Required | `starting_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `cycle_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `scale_denoise` | `COMBO` | Dropdown |
| Required | `scale_sampling` | `COMBO` | Dropdown |
| Required | `vae` | `VAE` | VAE |
| Optional | `secondary_model` | `MODEL` | Diffusion model |
| Optional | `secondary_start_cycle` | `INT` | 2 to 16 |
| Optional | `upscale_model` | `UPSCALE_MODEL` | — |
| Optional | `processor_model` | `UPSCALE_MODEL` | — |
| Optional | `pos_additive` | `CONDITIONING` | Conditioning |
| Optional | `neg_additive` | `CONDITIONING` | Conditioning |
| Optional | `pos_add_mode` | `COMBO` | Dropdown |
| Optional | `pos_add_strength` | `FLOAT` | 0.01 to 1.0 |
| Optional | `pos_add_strength_scaling` | `COMBO` | Dropdown |
| Optional | `pos_add_strength_cutoff` | `FLOAT` | 0.01 to 10.0 |
| Optional | `neg_add_mode` | `COMBO` | Dropdown |
| Optional | `neg_add_strength` | `FLOAT` | 0.01 to 1.0 |
| Optional | `neg_add_strength_scaling` | `COMBO` | Dropdown |
| Optional | `neg_add_strength_cutoff` | `FLOAT` | 0.01 to 10.0 |
| Optional | `sharpen_strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `sharpen_radius` | `INT` | 1 to 12 |
| Optional | `steps_scaling` | `COMBO` | Dropdown |
| Optional | `steps_control` | `COMBO` | Dropdown |
| Optional | `steps_scaling_value` | `INT` | 1 to 20 |
| Optional | `steps_cutoff` | `INT` | 4 to 1000 |
| Optional | `denoise_cutoff` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `latent(s)` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
