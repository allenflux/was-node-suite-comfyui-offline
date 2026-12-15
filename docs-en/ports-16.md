# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Logic Boolean Primitive](#node-151) | `Logic Boolean Primitive` | 1 / 0 | `BOOLEAN` |
| [Logic Comparison AND](#node-152) | `Logic Comparison AND` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison OR](#node-153) | `Logic Comparison OR` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison XOR](#node-154) | `Logic Comparison XOR` | 2 / 0 | `BOOLEAN` |
| [Logic NOT](#node-155) | `Logic NOT` | 1 / 0 | `BOOLEAN` |
| [Lora Input Switch](#node-156) | `Lora Input Switch` | 5 / 0 | `MODEL` · `CLIP` |
| [Model Input Switch](#node-157) | `Model Input Switch` | 3 / 0 | `MODEL` |
| [Number Input Condition](#node-158) | `Number Input Condition` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Input Switch](#node-159) | `Number Input Switch` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Text Contains](#node-160) | `Text Contains` | 2 / 1 | `BOOLEAN` |

<a name="node-151"></a>

### Logic Boolean Primitive

Workflow ID `Logic Boolean Primitive` · Menu `WAS Suite/Logic`

![Logic Boolean Primitive · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-152"></a>

### Logic Comparison AND

Workflow ID `Logic Comparison AND` · Menu `WAS Suite/Logic`

![Logic Comparison AND · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean_a` | `BOOLEAN` | Boolean |
| Required | `boolean_b` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-153"></a>

### Logic Comparison OR

Workflow ID `Logic Comparison OR` · Menu `WAS Suite/Logic`

![Logic Comparison OR · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean_a` | `BOOLEAN` | Boolean |
| Required | `boolean_b` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-154"></a>

### Logic Comparison XOR

Workflow ID `Logic Comparison XOR` · Menu `WAS Suite/Logic`

![Logic Comparison XOR · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean_a` | `BOOLEAN` | Boolean |
| Required | `boolean_b` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-155"></a>

### Logic NOT

Workflow ID `Logic NOT` · Menu `WAS Suite/Logic`

![Logic NOT · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `boolean` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-156"></a>

### Lora Input Switch

Workflow ID `Lora Input Switch` · Menu `WAS Suite/Logic`

![Lora Input Switch · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_a` | `MODEL` | Diffusion model |
| Required | `clip_a` | `CLIP` | Text encoder |
| Required | `model_b` | `MODEL` | Diffusion model |
| Required | `clip_b` | `CLIP` | Text encoder |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |

<a name="node-157"></a>

### Model Input Switch

Workflow ID `Model Input Switch` · Menu `WAS Suite/Logic`

![Model Input Switch · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_a` | `MODEL` | Diffusion model |
| Required | `model_b` | `MODEL` | Diffusion model |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-158"></a>

### Number Input Condition

Workflow ID `Number Input Condition` · Menu `WAS Suite/Logic`

![Number Input Condition · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_a` | `NUMBER` | — |
| Required | `number_b` | `NUMBER` | — |
| Required | `return_boolean` | `COMBO` | Dropdown |
| Required | `comparison` | `COMBO` | Dropdown |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-159"></a>

### Number Input Switch

Workflow ID `Number Input Switch` · Menu `WAS Suite/Logic`

![Number Input Switch · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number_a` | `NUMBER` | — |
| Required | `number_b` | `NUMBER` | — |
| Required | `boolean` | `BOOLEAN` | Connected input |
| Output 1 | `NUMBER` | `NUMBER` | — |
| Output 2 | `FLOAT` | `FLOAT` | Float |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-160"></a>

### Text Contains

Workflow ID `Text Contains` · Menu `WAS Suite/Logic`

![Text Contains · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `sub_text` | `STRING` | Text |
| Optional | `case_insensitive` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
