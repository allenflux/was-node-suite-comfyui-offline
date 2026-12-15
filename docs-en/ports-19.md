# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Prompt Multiple Styles Selector](#node-181) | `Prompt Multiple Styles Selector` | 4 / 0 | `STRING` |
| [Prompt Styles Selector](#node-182) | `Prompt Styles Selector` | 1 / 0 | `STRING` |
| [Text Concatenate](#node-183) | `Text Concatenate` | 2 / 4 | `STRING` |
| [Text Dictionary Convert](#node-184) | `Text Dictionary Convert` | 1 / 0 | `DICT` |
| [Text Dictionary Get](#node-185) | `Text Dictionary Get` | 2 / 1 | `STRING` |
| [Text Dictionary Keys](#node-186) | `Text Dictionary Keys` | 1 / 0 | `LIST` |
| [Text Dictionary New](#node-187) | `Text Dictionary New` | 2 / 8 | `DICT` |
| [Text Dictionary To Text](#node-188) | `Text Dictionary To Text` | 1 / 0 | `STRING` |
| [Text Dictionary Update](#node-189) | `Text Dictionary Update` | 2 / 2 | `DICT` |
| [Text List](#node-190) | `Text List` | 0 / 7 | `LIST` |

<a name="node-181"></a>

### Prompt Multiple Styles Selector

Workflow ID `Prompt Multiple Styles Selector` · Menu `WAS Suite/Text`

![Prompt Multiple Styles Selector · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `style1` | `COMBO` | Dropdown |
| Required | `style2` | `COMBO` | Dropdown |
| Required | `style3` | `COMBO` | Dropdown |
| Required | `style4` | `COMBO` | Dropdown |
| Output 1 | `positive_string` | `STRING` | Text |
| Output 2 | `negative_string` | `STRING` | Text |

<a name="node-182"></a>

### Prompt Styles Selector

Workflow ID `Prompt Styles Selector` · Menu `WAS Suite/Text`

![Prompt Styles Selector · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `style` | `COMBO` | Dropdown |
| Output 1 | `positive_string` | `STRING` | Text |
| Output 2 | `negative_string` | `STRING` | Text |

<a name="node-183"></a>

### Text Concatenate

Workflow ID `Text Concatenate` · Menu `WAS Suite/Text`

![Text Concatenate · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `delimiter` | `STRING` | Text |
| Required | `clean_whitespace` | `COMBO` | Dropdown |
| Optional | `text_a` | `STRING` | Connected input |
| Optional | `text_b` | `STRING` | Connected input |
| Optional | `text_c` | `STRING` | Connected input |
| Optional | `text_d` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-184"></a>

### Text Dictionary Convert

Workflow ID `Text Dictionary Convert` · Menu `WAS Suite/Text`

![Text Dictionary Convert · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary_text` | `STRING` | Connected input |
| Output 1 | `DICT` | `DICT` | — |

<a name="node-185"></a>

### Text Dictionary Get

Workflow ID `Text Dictionary Get` · Menu `WAS Suite/Text`

![Text Dictionary Get · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary` | `DICT` | — |
| Required | `key` | `STRING` | Text |
| Optional | `default_value` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-186"></a>

### Text Dictionary Keys

Workflow ID `Text Dictionary Keys` · Menu `WAS Suite/Text`

![Text Dictionary Keys · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary` | `DICT` | — |
| Output 1 | `LIST` | `LIST` | — |

<a name="node-187"></a>

### Text Dictionary New

Workflow ID `Text Dictionary New` · Menu `WAS Suite/Text`

![Text Dictionary New · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `key_1` | `STRING` | Text |
| Required | `value_1` | `STRING` | Text |
| Optional | `key_2` | `STRING` | Text |
| Optional | `value_2` | `STRING` | Text |
| Optional | `key_3` | `STRING` | Text |
| Optional | `value_3` | `STRING` | Text |
| Optional | `key_4` | `STRING` | Text |
| Optional | `value_4` | `STRING` | Text |
| Optional | `key_5` | `STRING` | Text |
| Optional | `value_5` | `STRING` | Text |
| Output 1 | `DICT` | `DICT` | — |

<a name="node-188"></a>

### Text Dictionary To Text

Workflow ID `Text Dictionary To Text` · Menu `WAS Suite/Text`

![Text Dictionary To Text · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary` | `DICT` | — |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-189"></a>

### Text Dictionary Update

Workflow ID `Text Dictionary Update` · Menu `WAS Suite/Text`

![Text Dictionary Update · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary_a` | `DICT` | — |
| Required | `dictionary_b` | `DICT` | — |
| Optional | `dictionary_c` | `DICT` | — |
| Optional | `dictionary_d` | `DICT` | — |
| Output 1 | `DICT` | `DICT` | — |

<a name="node-190"></a>

### Text List

Workflow ID `Text List` · Menu `WAS Suite/Text`

![Text List · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `text_a` | `STRING` | Connected input |
| Optional | `text_b` | `STRING` | Connected input |
| Optional | `text_c` | `STRING` | Connected input |
| Optional | `text_d` | `STRING` | Connected input |
| Optional | `text_e` | `STRING` | Connected input |
| Optional | `text_f` | `STRING` | Connected input |
| Optional | `text_g` | `STRING` | Connected input |
| Output 1 | `LIST` | `LIST` | — |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
