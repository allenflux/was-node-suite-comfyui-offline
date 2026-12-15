# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BLIP Model Loader](#node-131) | `BLIP Model Loader` | 3 / 0 | `BLIP_MODEL` |
| [Checkpoint Loader (Simple)](#node-132) | `Checkpoint Loader (Simple)` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [CLIPSeg Model Loader](#node-133) | `CLIPSeg Model Loader` | 1 / 0 | `CLIPSEG_MODEL` |
| [Load Lora](#node-134) | `Load Lora` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [Lora Loader](#node-135) | `Lora Loader` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [MiDaS Model Loader](#node-136) | `MiDaS Model Loader` | 1 / 0 | `MIDAS_MODEL` |
| [unCLIP Checkpoint Loader](#node-137) | `unCLIP Checkpoint Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Upscale Model Loader](#node-138) | `Upscale Model Loader` | 1 / 0 | `UPSCALE_MODEL` · `STRING` |
| [Checkpoint Loader](#node-139) | `Checkpoint Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Hub Model Down-Loader](#node-140) | `Diffusers Hub Model Down-Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |

<a name="node-131"></a>

### BLIP Model Loader

Workflow ID `BLIP Model Loader` · Menu `WAS Suite/Loaders`

![BLIP Model Loader · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blip_model` | `STRING` | Text |
| Required | `vqa_model_id` | `STRING` | Text |
| Required | `device` | `COMBO` | `cuda` / `cpu` |
| Output 1 | `BLIP_MODEL` | `BLIP_MODEL` | — |

<a name="node-132"></a>

### Checkpoint Loader (Simple)

Workflow ID `Checkpoint Loader (Simple)` · Menu `WAS Suite/Loaders`

![Checkpoint Loader (Simple) · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |
| Output 4 | `NAME_STRING` | `STRING` | Text |

<a name="node-133"></a>

### CLIPSeg Model Loader

Workflow ID `CLIPSeg Model Loader` · Menu `WAS Suite/Loaders`

![CLIPSeg Model Loader · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `STRING` | Text |
| Output 1 | `clipseg_model` | `CLIPSEG_MODEL` | — |

<a name="node-134"></a>

### Load Lora

Workflow ID `Load Lora` · Menu `WAS Suite/Loaders`

![Load Lora · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `strength_model` | `FLOAT` | -10.0 to 10.0 |
| Required | `strength_clip` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `NAME_STRING` | `STRING` | Text |

<a name="node-135"></a>

### Lora Loader

Workflow ID `Lora Loader` · Menu `WAS Suite/Loaders`

![Lora Loader · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `strength_model` | `FLOAT` | -10.0 to 10.0 |
| Required | `strength_clip` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `NAME_STRING` | `STRING` | Text |

<a name="node-136"></a>

### MiDaS Model Loader

Workflow ID `MiDaS Model Loader` · Menu `WAS Suite/Loaders`

![MiDaS Model Loader · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `midas_model` | `COMBO` | Dropdown |
| Output 1 | `midas_model` | `MIDAS_MODEL` | — |

<a name="node-137"></a>

### unCLIP Checkpoint Loader

Workflow ID `unCLIP Checkpoint Loader` · Menu `WAS Suite/Loaders`

![unCLIP Checkpoint Loader · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |
| Output 4 | `CLIP_VISION` | `CLIP_VISION` | — |
| Output 5 | `NAME_STRING` | `STRING` | Text |

<a name="node-138"></a>

### Upscale Model Loader

Workflow ID `Upscale Model Loader` · Menu `WAS Suite/Loaders`

![Upscale Model Loader · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |
| Output 2 | `MODEL_NAME_TEXT` | `STRING` | Text |

<a name="node-139"></a>

### Checkpoint Loader

Workflow ID `Checkpoint Loader` · Menu `WAS Suite/Loaders/Advanced`

![Checkpoint Loader · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `config_name` | `COMBO` | Dropdown |
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |
| Output 4 | `NAME_STRING` | `STRING` | Text |

<a name="node-140"></a>

### Diffusers Hub Model Down-Loader

Workflow ID `Diffusers Hub Model Down-Loader` · Menu `WAS Suite/Loaders/Advanced`

![Diffusers Hub Model Down-Loader · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `repo_id` | `STRING` | Text |
| Required | `revision` | `STRING` | Text |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |
| Output 4 | `NAME_STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
