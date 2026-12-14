# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Prompt Multiple Styles Selector`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Prompt Multiple Styles Selector"]
    A["style1 · COMBO<br/>style2 · COMBO<br/>style3 · COMBO<br/>style4 · COMBO"] -->|必填| N
    N -->|输出| Z["positive_string · STRING<br/>negative_string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `style1` | `COMBO` | 下拉选项 |
| 必填 | `style2` | `COMBO` | 下拉选项 |
| 必填 | `style3` | `COMBO` | 下拉选项 |
| 必填 | `style4` | `COMBO` | 下拉选项 |
| 输出 1 | `positive_string` | `STRING` | 文本 |
| 输出 2 | `negative_string` | `STRING` | 文本 |

<a name="node-182"></a>

### Prompt Styles Selector

工作流标识 `Prompt Styles Selector`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Prompt Styles Selector"]
    A["style · COMBO"] -->|必填| N
    N -->|输出| Z["positive_string · STRING<br/>negative_string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `style` | `COMBO` | 下拉选项 |
| 输出 1 | `positive_string` | `STRING` | 文本 |
| 输出 2 | `negative_string` | `STRING` | 文本 |

<a name="node-183"></a>

### Text Concatenate

工作流标识 `Text Concatenate`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Concatenate"]
    A["delimiter · STRING<br/>clean_whitespace · COMBO"] -->|必填| N
    B["text_a · STRING<br/>text_b · STRING<br/>text_c · STRING<br/>text_d · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `clean_whitespace` | `COMBO` | 下拉选项 |
| 可选 | `text_a` | `STRING` | 接线输入 |
| 可选 | `text_b` | `STRING` | 接线输入 |
| 可选 | `text_c` | `STRING` | 接线输入 |
| 可选 | `text_d` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-184"></a>

### Text Dictionary Convert

工作流标识 `Text Dictionary Convert`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary Convert"]
    A["dictionary_text · STRING"] -->|必填| N
    N -->|输出| Z["DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary_text` | `STRING` | 接线输入 |
| 输出 1 | `DICT` | `DICT` | — |

<a name="node-185"></a>

### Text Dictionary Get

工作流标识 `Text Dictionary Get`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary Get"]
    A["dictionary · DICT<br/>key · STRING"] -->|必填| N
    B["default_value · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary` | `DICT` | — |
| 必填 | `key` | `STRING` | 文本 |
| 可选 | `default_value` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-186"></a>

### Text Dictionary Keys

工作流标识 `Text Dictionary Keys`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary Keys"]
    A["dictionary · DICT"] -->|必填| N
    N -->|输出| Z["LIST"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary` | `DICT` | — |
| 输出 1 | `LIST` | `LIST` | — |

<a name="node-187"></a>

### Text Dictionary New

工作流标识 `Text Dictionary New`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary New"]
    A["key_1 · STRING<br/>value_1 · STRING"] -->|必填| N
    B["key_2 · STRING<br/>value_2 · STRING<br/>key_3 · STRING<br/>value_3 · STRING<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `key_1` | `STRING` | 文本 |
| 必填 | `value_1` | `STRING` | 文本 |
| 可选 | `key_2` | `STRING` | 文本 |
| 可选 | `value_2` | `STRING` | 文本 |
| 可选 | `key_3` | `STRING` | 文本 |
| 可选 | `value_3` | `STRING` | 文本 |
| 可选 | `key_4` | `STRING` | 文本 |
| 可选 | `value_4` | `STRING` | 文本 |
| 可选 | `key_5` | `STRING` | 文本 |
| 可选 | `value_5` | `STRING` | 文本 |
| 输出 1 | `DICT` | `DICT` | — |

<a name="node-188"></a>

### Text Dictionary To Text

工作流标识 `Text Dictionary To Text`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary To Text"]
    A["dictionary · DICT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary` | `DICT` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-189"></a>

### Text Dictionary Update

工作流标识 `Text Dictionary Update`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Dictionary Update"]
    A["dictionary_a · DICT<br/>dictionary_b · DICT"] -->|必填| N
    B["dictionary_c · DICT<br/>dictionary_d · DICT"] -->|可选| N
    N -->|输出| Z["DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary_a` | `DICT` | — |
| 必填 | `dictionary_b` | `DICT` | — |
| 可选 | `dictionary_c` | `DICT` | — |
| 可选 | `dictionary_d` | `DICT` | — |
| 输出 1 | `DICT` | `DICT` | — |

<a name="node-190"></a>

### Text List

工作流标识 `Text List`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text List"]
    B["text_a · STRING<br/>text_b · STRING<br/>text_c · STRING<br/>text_d · STRING<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["LIST"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `text_a` | `STRING` | 接线输入 |
| 可选 | `text_b` | `STRING` | 接线输入 |
| 可选 | `text_c` | `STRING` | 接线输入 |
| 可选 | `text_d` | `STRING` | 接线输入 |
| 可选 | `text_e` | `STRING` | 接线输入 |
| 可选 | `text_f` | `STRING` | 接线输入 |
| 可选 | `text_g` | `STRING` | 接线输入 |
| 输出 1 | `LIST` | `LIST` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
