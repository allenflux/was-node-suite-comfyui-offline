# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text List Concatenate](#node-191) | `Text List Concatenate` | 0 / 4 | `LIST` |
| [Text List to Text](#node-192) | `Text List to Text` | 2 / 0 | `STRING` |
| [Text Load Line From File](#node-193) | `Text Load Line From File` | 5 / 1 | `STRING` · `DICT` |
| [Text Multiline](#node-194) | `Text Multiline` | 1 / 0 | `STRING` |
| [Text Multiline (Code Compatible)](#node-195) | `Text Multiline (Code Compatible)` | 1 / 0 | `STRING` |
| [Text Random Line](#node-196) | `Text Random Line` | 2 / 0 | `STRING` |
| [Text Random Prompt](#node-197) | `Text Random Prompt` | 1 / 0 | `STRING` |
| [Text String](#node-198) | `Text String` | 1 / 3 | `STRING` |
| [BLIP Analyze Image](#node-199) | `BLIP Analyze Image` | 4 / 5 | `STRING` |
| [String to Text](#node-200) | `String to Text` | 1 / 0 | `STRING` |

<a name="node-191"></a>

### Text List Concatenate

Workflow ID `Text List Concatenate` · Menu `WAS Suite/Text`

![Text List Concatenate · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `list_a` | `LIST` | Connected input |
| Optional | `list_b` | `LIST` | Connected input |
| Optional | `list_c` | `LIST` | Connected input |
| Optional | `list_d` | `LIST` | Connected input |
| Output 1 | `LIST` | `LIST` | — |

<a name="node-192"></a>

### Text List to Text

Workflow ID `Text List to Text` · Menu `WAS Suite/Text`

![Text List to Text · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `delimiter` | `STRING` | Text |
| Required | `text_list` | `LIST` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-193"></a>

### Text Load Line From File

Workflow ID `Text Load Line From File` · Menu `WAS Suite/Text`

![Text Load Line From File · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `file_path` | `STRING` | Text |
| Required | `dictionary_name` | `STRING` | Text |
| Required | `label` | `STRING` | Text |
| Required | `mode` | `COMBO` | `automatic` / `index` |
| Required | `index` | `INT` | Integer |
| Optional | `multiline_text` | `STRING` | Connected input |
| Output 1 | `line_text` | `STRING` | Text |
| Output 2 | `dictionary` | `DICT` | — |

<a name="node-194"></a>

### Text Multiline

Workflow ID `Text Multiline` · Menu `WAS Suite/Text`

![Text Multiline · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-195"></a>

### Text Multiline (Code Compatible)

Workflow ID `Text Multiline (Code Compatible)` · Menu `WAS Suite/Text`

![Text Multiline (Code Compatible) · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-196"></a>

### Text Random Line

Workflow ID `Text Random Line` · Menu `WAS Suite/Text`

![Text Random Line · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-197"></a>

### Text Random Prompt

Workflow ID `Text Random Prompt` · Menu `WAS Suite/Text`

![Text Random Prompt · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `search_seed` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-198"></a>

### Text String

Workflow ID `Text String` · Menu `WAS Suite/Text`

![Text String · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `text_b` | `STRING` | Text |
| Optional | `text_c` | `STRING` | Text |
| Optional | `text_d` | `STRING` | Text |
| Output 1 | `TEXT` | `STRING` | Text |
| Output 2 | `TEXT_B` | `STRING` | Text |
| Output 3 | `TEXT_C` | `STRING` | Text |
| Output 4 | `TEXT_D` | `STRING` | Text |

<a name="node-199"></a>

### BLIP Analyze Image

Workflow ID `BLIP Analyze Image` · Menu `WAS Suite/Text/AI`

![BLIP Analyze Image · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mode` | `COMBO` | `caption` / `interrogate` |
| Required | `question` | `STRING` | Text |
| Required | `blip_model` | `BLIP_MODEL` | — |
| Optional | `min_length` | `INT` | 1 to 1024 |
| Optional | `max_length` | `INT` | 2 to 1024 |
| Optional | `num_beams` | `INT` | 1 to 12 |
| Optional | `no_repeat_ngram_size` | `INT` | 1 to 12 |
| Optional | `early_stopping` | `BOOLEAN` | Boolean |
| Output 1 | `FULL_CAPTIONS` | `STRING` | Text |
| Output 2 | `CAPTIONS` | `STRING` | List |

<a name="node-200"></a>

### String to Text

Workflow ID `String to Text` · Menu `WAS Suite/Text/Operations`

![String to Text · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
