# was-node-suite-comfyui · 接线图册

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

```mermaid
flowchart LR
    N["Logic Boolean Primitive"]
    A["boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-152"></a>

### Logic Comparison AND

工作流标识 `Logic Comparison AND`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Logic Comparison AND"]
    A["boolean_a · BOOLEAN<br/>boolean_b · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-153"></a>

### Logic Comparison OR

工作流标识 `Logic Comparison OR`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Logic Comparison OR"]
    A["boolean_a · BOOLEAN<br/>boolean_b · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-154"></a>

### Logic Comparison XOR

工作流标识 `Logic Comparison XOR`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Logic Comparison XOR"]
    A["boolean_a · BOOLEAN<br/>boolean_b · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean_a` | `BOOLEAN` | 布尔值 |
| 必填 | `boolean_b` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-155"></a>

### Logic NOT

工作流标识 `Logic NOT`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Logic NOT"]
    A["boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `boolean` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-156"></a>

### Lora Input Switch

工作流标识 `Lora Input Switch`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Lora Input Switch"]
    A["model_a · MODEL<br/>clip_a · CLIP<br/>model_b · MODEL<br/>clip_b · CLIP<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Model Input Switch"]
    A["model_a · MODEL<br/>model_b · MODEL<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_a` | `MODEL` | 扩散模型 |
| 必填 | `model_b` | `MODEL` | 扩散模型 |
| 必填 | `boolean` | `BOOLEAN` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-158"></a>

### Number Input Condition

工作流标识 `Number Input Condition`　·　菜单 `WAS Suite/Logic`

```mermaid
flowchart LR
    N["Number Input Condition"]
    A["number_a · NUMBER<br/>number_b · NUMBER<br/>return_boolean · COMBO<br/>comparison · COMBO"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Number Input Switch"]
    A["number_a · NUMBER<br/>number_b · NUMBER<br/>boolean · BOOLEAN"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Text Contains"]
    A["text · STRING<br/>sub_text · STRING"] -->|必填| N
    B["case_insensitive · BOOLEAN"] -->|可选| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `sub_text` | `STRING` | 文本 |
| 可选 | `case_insensitive` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
