# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Logic Boolean Primitive`　·　菜单 `WAS Suite/Logic`

![Logic Boolean Primitive · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-152"></a>

### Logic Comparison AND

工作流标识 `Logic Comparison AND`　·　菜单 `WAS Suite/Logic`

![Logic Comparison AND · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-153"></a>

### Logic Comparison OR

工作流标识 `Logic Comparison OR`　·　菜单 `WAS Suite/Logic`

![Logic Comparison OR · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-154"></a>

### Logic Comparison XOR

工作流标识 `Logic Comparison XOR`　·　菜单 `WAS Suite/Logic`

![Logic Comparison XOR · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-155"></a>

### Logic NOT

工作流标识 `Logic NOT`　·　菜单 `WAS Suite/Logic`

![Logic NOT · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-156"></a>

### Lora Input Switch

工作流标识 `Lora Input Switch`　·　菜单 `WAS Suite/Logic`

![Lora Input Switch · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_a` | `MODEL` | 扩散模型 |
| 必填 | `clip_a` | `CLIP` | 文本编码器 |
| 必填 | `model_b` | `MODEL` | 扩散模型 |
| 必填 | `clip_b` | `CLIP` | 文本编码器 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-157"></a>

### Model Input Switch

工作流标识 `Model Input Switch`　·　菜单 `WAS Suite/Logic`

![Model Input Switch · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_a` | `MODEL` | 扩散模型 |
| 必填 | `model_b` | `MODEL` | 扩散模型 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-158"></a>

### Number Input Condition

工作流标识 `Number Input Condition`　·　菜单 `WAS Suite/Logic`

![Number Input Condition · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_a` | `NUMBER` | — |
| 必填 | `number_b` | `NUMBER` | — |
| 必填 | `return_boolean` | `COMBO` | 下拉选项 |
| 必填 | `comparison` | `COMBO` | 下拉选项 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-159"></a>

### Number Input Switch

工作流标识 `Number Input Switch`　·　菜单 `WAS Suite/Logic`

![Number Input Switch · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_a` | `NUMBER` | — |
| 必填 | `number_b` | `NUMBER` | — |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-160"></a>

### Text Contains

工作流标识 `Text Contains`　·　菜单 `WAS Suite/Logic`

![Text Contains · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `sub_text` | `STRING` | 文本 |
| 可选 | `case_insensitive` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
