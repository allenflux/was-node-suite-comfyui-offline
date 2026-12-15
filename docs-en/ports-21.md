# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Shuffle](#node-201) | `Text Shuffle` | 3 / 0 | `STRING` |
| [Text Sort](#node-202) | `Text Sort` | 2 / 0 | `STRING` |
| [Text String Truncate](#node-203) | `Text String Truncate` | 4 / 3 | `STRING` |
| [Text to Conditioning](#node-204) | `Text to Conditioning` | 2 / 0 | `CONDITIONING` |
| [Text to Number](#node-205) | `Text to Number` | 1 / 0 | `NUMBER` |
| [Text to String](#node-206) | `Text to String` | 1 / 0 | `STRING` |
| [Text Parse A1111 Embeddings](#node-207) | `Text Parse A1111 Embeddings` | 1 / 0 | `STRING` |
| [Text Parse Noodle Soup Prompts](#node-208) | `Text Parse Noodle Soup Prompts` | 4 / 0 | `STRING` |
| [Text Compare](#node-209) | `Text Compare` | 4 / 0 | `STRING` · `BOOLEAN` · `NUMBER` |
| [Text Find](#node-210) | `Text Find` | 3 / 0 | `BOOLEAN` |

<a name="node-201"></a>

### Text Shuffle

Workflow ID `Text Shuffle` · Menu `WAS Suite/Text/Operations`

![Text Shuffle · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `separator` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-202"></a>

### Text Sort

Workflow ID `Text Sort` · Menu `WAS Suite/Text/Operations`

![Text Sort · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `separator` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-203"></a>

### Text String Truncate

Workflow ID `Text String Truncate` · Menu `WAS Suite/Text/Operations`

![Text String Truncate · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `truncate_by` | `COMBO` | Dropdown |
| Required | `truncate_from` | `COMBO` | Dropdown |
| Required | `truncate_to` | `INT` | -99999999 to 99999999 |
| Optional | `text_b` | `STRING` | Connected input |
| Optional | `text_c` | `STRING` | Connected input |
| Optional | `text_d` | `STRING` | Connected input |
| Output 1 | `TEXT` | `STRING` | Text |
| Output 2 | `TEXT_B` | `STRING` | Text |
| Output 3 | `TEXT_C` | `STRING` | Text |
| Output 4 | `TEXT_D` | `STRING` | Text |

<a name="node-204"></a>

### Text to Conditioning

Workflow ID `Text to Conditioning` · Menu `WAS Suite/Text/Operations`

![Text to Conditioning · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `text` | `STRING` | Connected input |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-205"></a>

### Text to Number

Workflow ID `Text to Number` · Menu `WAS Suite/Text/Operations`

![Text to Number · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `NUMBER` | `NUMBER` | — |

<a name="node-206"></a>

### Text to String

Workflow ID `Text to String` · Menu `WAS Suite/Text/Operations`

![Text to String · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-207"></a>

### Text Parse A1111 Embeddings

Workflow ID `Text Parse A1111 Embeddings` · Menu `WAS Suite/Text/Parse`

![Text Parse A1111 Embeddings · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-208"></a>

### Text Parse Noodle Soup Prompts

Workflow ID `Text Parse Noodle Soup Prompts` · Menu `WAS Suite/Text/Parse`

![Text Parse Noodle Soup Prompts · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `Noodle Soup Prompts` / `Wildcards` |
| Required | `noodle_key` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `text` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-209"></a>

### Text Compare

Workflow ID `Text Compare` · Menu `WAS Suite/Text/Search`

![Text Compare · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_a` | `STRING` | Connected input |
| Required | `text_b` | `STRING` | Connected input |
| Required | `mode` | `COMBO` | `similarity` / `difference` |
| Required | `tolerance` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `TEXT_A_PASS` | `STRING` | Text |
| Output 2 | `TEXT_B_PASS` | `STRING` | Text |
| Output 3 | `BOOLEAN` | `BOOLEAN` | Boolean |
| Output 4 | `SCORE_NUMBER` | `NUMBER` | — |
| Output 5 | `COMPARISON_TEXT` | `STRING` | Text |

<a name="node-210"></a>

### Text Find

Workflow ID `Text Find` · Menu `WAS Suite/Text/Search`

![Text Find · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `substring` | `STRING` | Text |
| Required | `pattern` | `STRING` | Text |
| Output 1 | `found` | `BOOLEAN` | Boolean |

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)
