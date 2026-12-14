# was-node-suite-comfyui · 接线图册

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

```mermaid
flowchart LR
    N["Text Input Switch"]
    A["text_a · STRING<br/>text_b · STRING<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_a` | `STRING` | 接线输入 |
| 必填 | `text_b` | `STRING` | 接线输入 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-162"></a>

### Upscale Model Switch

工作流标识 `Upscale Model Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Upscale Model Switch"]
    A["upscale_model_a · UPSCALE_MODEL<br/>upscale_model_b · UPSCALE_MODEL<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["UPSCALE_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model_a` | `UPSCALE_MODEL` | — |
| 必填 | `upscale_model_b` | `UPSCALE_MODEL` | — |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-163"></a>

### VAE Input Switch

工作流标识 `VAE Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["VAE Input Switch"]
    A["vae_a · VAE<br/>vae_b · VAE<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_a` | `VAE` | 图像编解码器 |
| 必填 | `vae_b` | `VAE` | 图像编解码器 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-164"></a>

### Constant Number

工作流标识 `Constant Number`　·　菜单 `WAS Suite/Number`

```mermaid
flowchart LR
    N["Constant Number"]
    A["number_type · COMBO<br/>number · FLOAT"] -->|必填| N
    B["number_as_text · STRING"] -->|可选| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Number Counter"]
    A["number_type · COMBO<br/>mode · COMBO<br/>start · FLOAT<br/>stop · FLOAT<br/>另有 1 项"] -->|必填| N
    B["reset_bool · NUMBER"] -->|可选| N
    N -->|输出| Z["number · NUMBER<br/>float · FLOAT<br/>int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Number PI"]
    N -->|输出| Z["NUMBER<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-167"></a>

### Random Number

工作流标识 `Random Number`　·　菜单 `WAS Suite/Number`

```mermaid
flowchart LR
    N["Random Number"]
    A["number_type · COMBO<br/>minimum · FLOAT<br/>maximum · FLOAT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Seed"]
    A["seed · INT"] -->|必填| N
    N -->|输出| Z["seed · SEED<br/>number · NUMBER<br/>float · FLOAT<br/>int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["True Random.org Number Generator"]
    A["api_key · STRING<br/>minimum · FLOAT<br/>maximum · FLOAT<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Number Multiple Of"]
    A["number · NUMBER<br/>multiple · INT"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 必填 | `multiple` | `INT` | 整数 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
