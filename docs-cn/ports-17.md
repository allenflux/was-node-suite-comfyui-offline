# WAS Node Suite · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Text Input Switch`　·　菜单 `WAS Suite/Logic`

![Text Input Switch · 接线图](art/node-161.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_a` | `STRING` | 接线输入 |
| 必填 | `text_b` | `STRING` | 接线输入 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-162"></a>

### Upscale Model Switch

工作流标识 `Upscale Model Switch`　·　菜单 `WAS Suite/Logic`

![Upscale Model Switch · 接线图](art/node-162.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model_a` | `UPSCALE_MODEL` | — |
| 必填 | `upscale_model_b` | `UPSCALE_MODEL` | — |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-163"></a>

### VAE Input Switch

工作流标识 `VAE Input Switch`　·　菜单 `WAS Suite/Logic`

![VAE Input Switch · 接线图](art/node-163.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_a` | `VAE` | 图像编解码器 |
| 必填 | `vae_b` | `VAE` | 图像编解码器 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-164"></a>

### Constant Number

工作流标识 `Constant Number`　·　菜单 `WAS Suite/Number`

![Constant Number · 接线图](art/node-164.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_type` | `COMBO` | 下拉选项 |
| 必填 | `number` | `FLOAT` | 浮点数 |
| 可选 | `number_as_text` | `STRING` | 接线输入 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-165"></a>

### Number Counter

工作流标识 `Number Counter`　·　菜单 `WAS Suite/Number`

![Number Counter · 接线图](art/node-165.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_type` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `COMBO` | `increment` / `decrement` / `increment_to_stop` / `decrement_to_stop` / `reset_after_stop` |
| 必填 | `start` | `FLOAT` | 浮点数 |
| 必填 | `stop` | `FLOAT` | 浮点数 |
| 必填 | `step` | `FLOAT` | 0 ～ 99999 |
| 可选 | `reset_bool` | `NUMBER` | — |
| 输出 1 | `number` | `NUMBER` | — |
| 输出 2 | `float` | `FLOAT` | 浮点数 |
| 输出 3 | `int` | `INT` | 整数 |

<a name="node-166"></a>

### Number PI

工作流标识 `Number PI`　·　菜单 `WAS Suite/Number`

![Number PI · 接线图](art/node-166.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-167"></a>

### Random Number

工作流标识 `Random Number`　·　菜单 `WAS Suite/Number`

![Random Number · 接线图](art/node-167.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_type` | `COMBO` | 下拉选项 |
| 必填 | `minimum` | `FLOAT` | 浮点数 |
| 必填 | `maximum` | `FLOAT` | 浮点数 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-168"></a>

### Seed

工作流标识 `Seed`　·　菜单 `WAS Suite/Number`

![Seed · 接线图](art/node-168.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `SEED` | — |
| 输出 2 | `number` | `NUMBER` | — |
| 输出 3 | `float` | `FLOAT` | 浮点数 |
| 输出 4 | `int` | `INT` | 整数 |

<a name="node-169"></a>

### True Random.org Number Generator

工作流标识 `True Random.org Number Generator`　·　菜单 `WAS Suite/Number`

![True Random.org Number Generator · 接线图](art/node-169.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `api_key` | `STRING` | 文本 |
| 必填 | `minimum` | `FLOAT` | 浮点数 |
| 必填 | `maximum` | `FLOAT` | 浮点数 |
| 必填 | `mode` | `COMBO` | `random` / `fixed` |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-170"></a>

### Number Multiple Of

工作流标识 `Number Multiple Of`　·　菜单 `WAS Suite/Number/Functions`

![Number Multiple Of · 接线图](art/node-170.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 必填 | `multiple` | `INT` | 整数 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
