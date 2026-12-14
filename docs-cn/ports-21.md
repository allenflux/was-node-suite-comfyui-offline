# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Text Shuffle`　·　菜单 `WAS Suite/Text/Operations`

![Text Shuffle · 接线图](art/node-201.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `separator` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-202"></a>

### Text Sort

工作流标识 `Text Sort`　·　菜单 `WAS Suite/Text/Operations`

![Text Sort · 接线图](art/node-202.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `separator` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-203"></a>

### Text String Truncate

工作流标识 `Text String Truncate`　·　菜单 `WAS Suite/Text/Operations`

![Text String Truncate · 接线图](art/node-203.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `truncate_by` | `COMBO` | 下拉选项 |
| 必填 | `truncate_from` | `COMBO` | 下拉选项 |
| 必填 | `truncate_to` | `INT` | -99999999 ～ 99999999 |
| 可选 | `text_b` | `STRING` | 接线输入 |
| 可选 | `text_c` | `STRING` | 接线输入 |
| 可选 | `text_d` | `STRING` | 接线输入 |
| 输出 1 | `TEXT` | `STRING` | 文本 |
| 输出 2 | `TEXT_B` | `STRING` | 文本 |
| 输出 3 | `TEXT_C` | `STRING` | 文本 |
| 输出 4 | `TEXT_D` | `STRING` | 文本 |

<a name="node-204"></a>

### Text to Conditioning

工作流标识 `Text to Conditioning`　·　菜单 `WAS Suite/Text/Operations`

![Text to Conditioning · 接线图](art/node-204.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-205"></a>

### Text to Number

工作流标识 `Text to Number`　·　菜单 `WAS Suite/Text/Operations`

![Text to Number · 接线图](art/node-205.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `NUMBER` | `NUMBER` | — |

<a name="node-206"></a>

### Text to String

工作流标识 `Text to String`　·　菜单 `WAS Suite/Text/Operations`

![Text to String · 接线图](art/node-206.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-207"></a>

### Text Parse A1111 Embeddings

工作流标识 `Text Parse A1111 Embeddings`　·　菜单 `WAS Suite/Text/Parse`

![Text Parse A1111 Embeddings · 接线图](art/node-207.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-208"></a>

### Text Parse Noodle Soup Prompts

工作流标识 `Text Parse Noodle Soup Prompts`　·　菜单 `WAS Suite/Text/Parse`

![Text Parse Noodle Soup Prompts · 接线图](art/node-208.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `Noodle Soup Prompts` / `Wildcards` |
| 必填 | `noodle_key` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-209"></a>

### Text Compare

工作流标识 `Text Compare`　·　菜单 `WAS Suite/Text/Search`

![Text Compare · 接线图](art/node-209.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_a` | `STRING` | 接线输入 |
| 必填 | `text_b` | `STRING` | 接线输入 |
| 必填 | `mode` | `COMBO` | `similarity` / `difference` |
| 必填 | `tolerance` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `TEXT_A_PASS` | `STRING` | 文本 |
| 输出 2 | `TEXT_B_PASS` | `STRING` | 文本 |
| 输出 3 | `BOOLEAN` | `BOOLEAN` | 布尔值 |
| 输出 4 | `SCORE_NUMBER` | `NUMBER` | — |
| 输出 5 | `COMPARISON_TEXT` | `STRING` | 文本 |

<a name="node-210"></a>

### Text Find

工作流标识 `Text Find`　·　菜单 `WAS Suite/Text/Search`

![Text Find · 接线图](art/node-210.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `substring` | `STRING` | 文本 |
| 必填 | `pattern` | `STRING` | 文本 |
| 输出 1 | `found` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)
