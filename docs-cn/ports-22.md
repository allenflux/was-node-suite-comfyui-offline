# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Text Find and Replace](#node-211) | `Text Find and Replace` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Find and Replace by Dictionary](#node-212) | `Text Find and Replace by Dictionary` | 4 / 0 | `STRING` |
| [Text Find and Replace Input](#node-213) | `Text Find and Replace Input` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Add Token by Input](#node-214) | `Text Add Token by Input` | 3 / 0 | 执行终点 |
| [Text Add Tokens](#node-215) | `Text Add Tokens` | 2 / 0 | 执行终点 |
| [Text Parse Tokens](#node-216) | `Text Parse Tokens` | 1 / 0 | `STRING` |
| [Bus Node](#node-217) | `Bus Node` | 0 / 6 | `BUS` · `MODEL` · `CLIP` … |
| [Hex to HSL](#node-218) | `Hex to HSL` | 1 / 1 | `INT` · `FLOAT` · `STRING` |
| [HSL to Hex](#node-219) | `HSL to Hex` | 1 / 0 | `STRING` |
| [CLIPSEG2](#node-220) | `CLIPSEG2` | 3 / 1 | `IMAGE` |

<a name="node-211"></a>

### Text Find and Replace

工作流标识 `Text Find and Replace`　·　菜单 `WAS Suite/Text/Search`

```mermaid
flowchart LR
    N["Text Find and Replace"]
    A["text · STRING<br/>find · STRING<br/>replace · STRING"] -->|必填| N
    N -->|输出| Z["result_text · STRING<br/>replacement_count_number · NUMBER<br/>replacement_count_float · FLOAT<br/>replacement_count_int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `find` | `STRING` | 文本 |
| 必填 | `replace` | `STRING` | 文本 |
| 输出 1 | `result_text` | `STRING` | 文本 |
| 输出 2 | `replacement_count_number` | `NUMBER` | — |
| 输出 3 | `replacement_count_float` | `FLOAT` | 浮点数 |
| 输出 4 | `replacement_count_int` | `INT` | 整数 |

<a name="node-212"></a>

### Text Find and Replace by Dictionary

工作流标识 `Text Find and Replace by Dictionary`　·　菜单 `WAS Suite/Text/Search`

```mermaid
flowchart LR
    N["Text Find and Replace by Dictionary"]
    A["text · STRING<br/>dictionary · DICT<br/>replacement_key · STRING<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `dictionary` | `DICT` | — |
| 必填 | `replacement_key` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-213"></a>

### Text Find and Replace Input

工作流标识 `Text Find and Replace Input`　·　菜单 `WAS Suite/Text/Search`

```mermaid
flowchart LR
    N["Text Find and Replace Input"]
    A["text · STRING<br/>find · STRING<br/>replace · STRING"] -->|必填| N
    N -->|输出| Z["result_text · STRING<br/>replacement_count_number · NUMBER<br/>replacement_count_float · FLOAT<br/>replacement_count_int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `find` | `STRING` | 接线输入 |
| 必填 | `replace` | `STRING` | 接线输入 |
| 输出 1 | `result_text` | `STRING` | 文本 |
| 输出 2 | `replacement_count_number` | `NUMBER` | — |
| 输出 3 | `replacement_count_float` | `FLOAT` | 浮点数 |
| 输出 4 | `replacement_count_int` | `INT` | 整数 |

<a name="node-214"></a>

### Text Add Token by Input

工作流标识 `Text Add Token by Input`　·　菜单 `WAS Suite/Text/Tokens`

```mermaid
flowchart LR
    N["Text Add Token by Input"]
    A["token_name · STRING<br/>token_value · STRING<br/>print_current_tokens · COMBO"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `token_name` | `STRING` | 接线输入 |
| 必填 | `token_value` | `STRING` | 接线输入 |
| 必填 | `print_current_tokens` | `COMBO` | 下拉选项 |

可作为工作流执行终点。

<a name="node-215"></a>

### Text Add Tokens

工作流标识 `Text Add Tokens`　·　菜单 `WAS Suite/Text/Tokens`

```mermaid
flowchart LR
    N["Text Add Tokens"]
    A["tokens · STRING<br/>print_current_tokens · COMBO"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tokens` | `STRING` | 文本 |
| 必填 | `print_current_tokens` | `COMBO` | 下拉选项 |

可作为工作流执行终点。

<a name="node-216"></a>

### Text Parse Tokens

工作流标识 `Text Parse Tokens`　·　菜单 `WAS Suite/Text/Tokens`

```mermaid
flowchart LR
    N["Text Parse Tokens"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-217"></a>

### Bus Node

工作流标识 `Bus Node`　·　菜单 `WAS Suite/Utilities`

```mermaid
flowchart LR
    N["Bus Node"]
    B["bus · BUS<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["bus · BUS<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `bus` | `BUS` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `bus` | `BUS` | — |
| 输出 2 | `model` | `MODEL` | 扩散模型 |
| 输出 3 | `clip` | `CLIP` | 文本编码器 |
| 输出 4 | `vae` | `VAE` | 图像编解码器 |
| 输出 5 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 6 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-218"></a>

### Hex to HSL

工作流标识 `Hex to HSL`　·　菜单 `WAS Suite/Utilities`

```mermaid
flowchart LR
    N["Hex to HSL"]
    A["hex_color · STRING"] -->|必填| N
    B["include_alpha · BOOLEAN"] -->|可选| N
    N -->|输出| Z["hue · INT<br/>saturation · INT<br/>lightness · INT<br/>alpha · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hex_color` | `STRING` | 文本 |
| 可选 | `include_alpha` | `BOOLEAN` | 布尔值 |
| 输出 1 | `hue` | `INT` | 整数 |
| 输出 2 | `saturation` | `INT` | 整数 |
| 输出 3 | `lightness` | `INT` | 整数 |
| 输出 4 | `alpha` | `FLOAT` | 浮点数 |
| 输出 5 | `hsl` | `STRING` | 文本 |

<a name="node-219"></a>

### HSL to Hex

工作流标识 `HSL to Hex`　·　菜单 `WAS Suite/Utilities`

```mermaid
flowchart LR
    N["HSL to Hex"]
    A["hsl_color · STRING"] -->|必填| N
    N -->|输出| Z["hex_color · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hsl_color` | `STRING` | 文本 |
| 输出 1 | `hex_color` | `STRING` | 文本 |

<a name="node-220"></a>

### CLIPSEG2

工作流标识 `CLIPSEG2`　·　菜单 `image/transformation`

```mermaid
flowchart LR
    N["CLIPSEG2"]
    A["image · IMAGE<br/>text · STRING<br/>use_cuda · BOOLEAN"] -->|必填| N
    B["clipseg_model · CLIPSEG_MODEL"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `use_cuda` | `BOOLEAN` | 布尔值 |
| 可选 | `clipseg_model` | `CLIPSEG_MODEL` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)
