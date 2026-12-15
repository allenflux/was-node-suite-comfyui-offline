# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Input Switch](#node-161) | `Text Input Switch` | 3 / 0 | `STRING` |
| [Upscale Model Switch](#node-162) | `Upscale Model Switch` | 3 / 0 | `UPSCALE_MODEL` |
| [VAE Input Switch](#node-163) | `VAE Input Switch` | 3 / 0 | `VAE` |
| [Constant Number](#node-164) | `Constant Number` | 2 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number Counter](#node-165) | `Number Counter` | 5 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number PI](#node-166) | `Number PI` | 0 / 0 | `NUMBER` · `FLOAT` |
| [Random Number](#node-167) | `Random Number` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Seed](#node-168) | `Seed` | 1 / 0 | `SEED` · `NUMBER` · `FLOAT` … |
| [True Random.org Number Generator](#node-169) | `True Random.org Number Generator` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Multiple Of](#node-170) | `Number Multiple Of` | 2 / 0 | `NUMBER` · `FLOAT` · `INT` |

<a name="node-161"></a>

### Text Input Switch

Workflow ID `Text Input Switch` · Menu `WAS Suite/Logic`

![Text Input Switch · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_a` | `STRING` | Connected input |
| Required | `text_b` | `STRING` | Connected input |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-162"></a>

### Upscale Model Switch

Workflow ID `Upscale Model Switch` · Menu `WAS Suite/Logic`

![Upscale Model Switch · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upscale_model_a` | `UPSCALE_MODEL` | — |
| Required | `upscale_model_b` | `UPSCALE_MODEL` | — |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-163"></a>

### VAE Input Switch

Workflow ID `VAE Input Switch` · Menu `WAS Suite/Logic`

![VAE Input Switch · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae_a` | `VAE` | VAE |
| Required | `vae_b` | `VAE` | VAE |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `VAE` | `VAE` | VAE |

<a name="node-164"></a>

### Constant Number

Workflow ID `Constant Number` · Menu `WAS Suite/Number`

![Constant Number · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_type` | `COMBO` | Dropdown |
| Required | `number` | `FLOAT` | Float |
| Optional | `number_as_text` | `STRING` | Connected input |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-165"></a>

### Number Counter

Workflow ID `Number Counter` · Menu `WAS Suite/Number`

![Number Counter · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_type` | `COMBO` | Dropdown |
| Required | `mode` | `COMBO` | `increment` / `decrement` / `increment_to_stop` / `decrement_to_stop` / `reset_after_stop` |
| Required | `start` | `FLOAT` | Float |
| Required | `stop` | `FLOAT` | Float |
| Required | `step` | `FLOAT` | 0 to 99999 |
| Optional | `reset_bool` | `NUMBER` | — |
| Output 1 | `number` | `NUMBER` | — |
| Output 2 | `float` | `FLOAT` | Float |
| Output 3 | `int` | `INT` | Integer |

<a name="node-166"></a>

### Number PI

Workflow ID `Number PI` · Menu `WAS Suite/Number`

![Number PI · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-167"></a>

### Random Number

Workflow ID `Random Number` · Menu `WAS Suite/Number`

![Random Number · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_type` | `COMBO` | Dropdown |
| Required | `minimum` | `FLOAT` | Float |
| Required | `maximum` | `FLOAT` | Float |
| Required | `seed` | `INT` | Integer |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-168"></a>

### Seed

Workflow ID `Seed` · Menu `WAS Suite/Number`

![Seed · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `SEED` | — |
| Output 2 | `number` | `NUMBER` | — |
| Output 3 | `float` | `FLOAT` | Float |
| Output 4 | `int` | `INT` | Integer |

<a name="node-169"></a>

### True Random.org Number Generator

Workflow ID `True Random.org Number Generator` · Menu `WAS Suite/Number`

![True Random.org Number Generator · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `api_key` | `STRING` | Text |
| Required | `minimum` | `FLOAT` | Float |
| Required | `maximum` | `FLOAT` | Float |
| Required | `mode` | `COMBO` | `random` / `fixed` |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-170"></a>

### Number Multiple Of

Workflow ID `Number Multiple Of` · Menu `WAS Suite/Number/Functions`

![Number Multiple Of · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Required | `multiple` | `INT` | Integer |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
