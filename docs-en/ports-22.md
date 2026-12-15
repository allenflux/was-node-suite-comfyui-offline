# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Find and Replace](#node-211) | `Text Find and Replace` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Find and Replace by Dictionary](#node-212) | `Text Find and Replace by Dictionary` | 4 / 0 | `STRING` |
| [Text Find and Replace Input](#node-213) | `Text Find and Replace Input` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Add Token by Input](#node-214) | `Text Add Token by Input` | 3 / 0 | Output node |
| [Text Add Tokens](#node-215) | `Text Add Tokens` | 2 / 0 | Output node |
| [Text Parse Tokens](#node-216) | `Text Parse Tokens` | 1 / 0 | `STRING` |
| [Bus Node](#node-217) | `Bus Node` | 0 / 6 | `BUS` · `MODEL` · `CLIP` … |
| [Hex to HSL](#node-218) | `Hex to HSL` | 1 / 1 | `INT` · `FLOAT` · `STRING` |
| [HSL to Hex](#node-219) | `HSL to Hex` | 1 / 0 | `STRING` |
| [CLIPSEG2](#node-220) | `CLIPSEG2` | 3 / 1 | `IMAGE` |

<a name="node-211"></a>

### Text Find and Replace

Workflow ID `Text Find and Replace` · Menu `WAS Suite/Text/Search`

![Text Find and Replace · wiring diagram](../docs-cn/art/node-211.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `find` | `STRING` | Text |
| Required | `replace` | `STRING` | Text |
| Output 1 | `result_text` | `STRING` | Text |
| Output 2 | `replacement_count_number` | `NUMBER` | — |
| Output 3 | `replacement_count_float` | `FLOAT` | Float |
| Output 4 | `replacement_count_int` | `INT` | Integer |

<a name="node-212"></a>

### Text Find and Replace by Dictionary

Workflow ID `Text Find and Replace by Dictionary` · Menu `WAS Suite/Text/Search`

![Text Find and Replace by Dictionary · wiring diagram](../docs-cn/art/node-212.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `dictionary` | `DICT` | — |
| Required | `replacement_key` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-213"></a>

### Text Find and Replace Input

Workflow ID `Text Find and Replace Input` · Menu `WAS Suite/Text/Search`

![Text Find and Replace Input · wiring diagram](../docs-cn/art/node-213.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `find` | `STRING` | Connected input |
| Required | `replace` | `STRING` | Connected input |
| Output 1 | `result_text` | `STRING` | Text |
| Output 2 | `replacement_count_number` | `NUMBER` | — |
| Output 3 | `replacement_count_float` | `FLOAT` | Float |
| Output 4 | `replacement_count_int` | `INT` | Integer |

<a name="node-214"></a>

### Text Add Token by Input

Workflow ID `Text Add Token by Input` · Menu `WAS Suite/Text/Tokens`

![Text Add Token by Input · wiring diagram](../docs-cn/art/node-214.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `token_name` | `STRING` | Connected input |
| Required | `token_value` | `STRING` | Connected input |
| Required | `print_current_tokens` | `COMBO` | Dropdown |

This node can serve as a workflow output.

<a name="node-215"></a>

### Text Add Tokens

Workflow ID `Text Add Tokens` · Menu `WAS Suite/Text/Tokens`

![Text Add Tokens · wiring diagram](../docs-cn/art/node-215.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tokens` | `STRING` | Text |
| Required | `print_current_tokens` | `COMBO` | Dropdown |

This node can serve as a workflow output.

<a name="node-216"></a>

### Text Parse Tokens

Workflow ID `Text Parse Tokens` · Menu `WAS Suite/Text/Tokens`

![Text Parse Tokens · wiring diagram](../docs-cn/art/node-216.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-217"></a>

### Bus Node

Workflow ID `Bus Node` · Menu `WAS Suite/Utilities`

![Bus Node · wiring diagram](../docs-cn/art/node-217.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `bus` | `BUS` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `bus` | `BUS` | — |
| Output 2 | `model` | `MODEL` | Diffusion model |
| Output 3 | `clip` | `CLIP` | Text encoder |
| Output 4 | `vae` | `VAE` | VAE |
| Output 5 | `positive` | `CONDITIONING` | Conditioning |
| Output 6 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-218"></a>

### Hex to HSL

Workflow ID `Hex to HSL` · Menu `WAS Suite/Utilities`

![Hex to HSL · wiring diagram](../docs-cn/art/node-218.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hex_color` | `STRING` | Text |
| Optional | `include_alpha` | `BOOLEAN` | Boolean |
| Output 1 | `hue` | `INT` | Integer |
| Output 2 | `saturation` | `INT` | Integer |
| Output 3 | `lightness` | `INT` | Integer |
| Output 4 | `alpha` | `FLOAT` | Float |
| Output 5 | `hsl` | `STRING` | Text |

<a name="node-219"></a>

### HSL to Hex

Workflow ID `HSL to Hex` · Menu `WAS Suite/Utilities`

![HSL to Hex · wiring diagram](../docs-cn/art/node-219.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hsl_color` | `STRING` | Text |
| Output 1 | `hex_color` | `STRING` | Text |

<a name="node-220"></a>

### CLIPSEG2

Workflow ID `CLIPSEG2` · Menu `image/transformation`

![CLIPSEG2 · wiring diagram](../docs-cn/art/node-220.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Required | `use_cuda` | `BOOLEAN` | Boolean |
| Optional | `clipseg_model` | `CLIPSEG_MODEL` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-21.md)
