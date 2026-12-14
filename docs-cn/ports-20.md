# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Text List Concatenate`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text List Concatenate"]
    B["list_a · LIST<br/>list_b · LIST<br/>list_c · LIST<br/>list_d · LIST"] -->|可选| N
    N -->|输出| Z["LIST"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `list_a` | `LIST` | 接线输入 |
| 可选 | `list_b` | `LIST` | 接线输入 |
| 可选 | `list_c` | `LIST` | 接线输入 |
| 可选 | `list_d` | `LIST` | 接线输入 |
| 输出 1 | `LIST` | `LIST` | — |

<a name="node-192"></a>

### Text List to Text

工作流标识 `Text List to Text`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text List to Text"]
    A["delimiter · STRING<br/>text_list · LIST"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `text_list` | `LIST` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-193"></a>

### Text Load Line From File

工作流标识 `Text Load Line From File`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Load Line From File"]
    A["file_path · STRING<br/>dictionary_name · STRING<br/>label · STRING<br/>mode · COMBO<br/>另有 1 项"] -->|必填| N
    B["multiline_text · STRING"] -->|可选| N
    N -->|输出| Z["line_text · STRING<br/>dictionary · DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `file_path` | `STRING` | 文本 |
| 必填 | `dictionary_name` | `STRING` | 文本 |
| 必填 | `label` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `automatic` / `index` |
| 必填 | `index` | `INT` | 整数 |
| 可选 | `multiline_text` | `STRING` | 接线输入 |
| 输出 1 | `line_text` | `STRING` | 文本 |
| 输出 2 | `dictionary` | `DICT` | — |

<a name="node-194"></a>

### Text Multiline

工作流标识 `Text Multiline`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Multiline"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-195"></a>

### Text Multiline (Code Compatible)

工作流标识 `Text Multiline (Code Compatible)`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Multiline (Code Compatible)"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-196"></a>

### Text Random Line

工作流标识 `Text Random Line`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Random Line"]
    A["text · STRING<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-197"></a>

### Text Random Prompt

工作流标识 `Text Random Prompt`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text Random Prompt"]
    A["search_seed · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `search_seed` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-198"></a>

### Text String

工作流标识 `Text String`　·　菜单 `WAS Suite/Text`

```mermaid
flowchart LR
    N["Text String"]
    A["text · STRING"] -->|必填| N
    B["text_b · STRING<br/>text_c · STRING<br/>text_d · STRING"] -->|可选| N
    N -->|输出| Z["TEXT · STRING<br/>TEXT_B · STRING<br/>TEXT_C · STRING<br/>TEXT_D · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `text_b` | `STRING` | 文本 |
| 可选 | `text_c` | `STRING` | 文本 |
| 可选 | `text_d` | `STRING` | 文本 |
| 输出 1 | `TEXT` | `STRING` | 文本 |
| 输出 2 | `TEXT_B` | `STRING` | 文本 |
| 输出 3 | `TEXT_C` | `STRING` | 文本 |
| 输出 4 | `TEXT_D` | `STRING` | 文本 |

<a name="node-199"></a>

### BLIP Analyze Image

工作流标识 `BLIP Analyze Image`　·　菜单 `WAS Suite/Text/AI`

```mermaid
flowchart LR
    N["BLIP Analyze Image"]
    A["images · IMAGE<br/>mode · COMBO<br/>question · STRING<br/>blip_model · BLIP_MODEL"] -->|必填| N
    B["min_length · INT<br/>max_length · INT<br/>num_beams · INT<br/>no_repeat_ngram_size · INT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["FULL_CAPTIONS · STRING<br/>CAPTIONS · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mode` | `COMBO` | `caption` / `interrogate` |
| 必填 | `question` | `STRING` | 文本 |
| 必填 | `blip_model` | `BLIP_MODEL` | — |
| 可选 | `min_length` | `INT` | 1 ～ 1024 |
| 可选 | `max_length` | `INT` | 2 ～ 1024 |
| 可选 | `num_beams` | `INT` | 1 ～ 12 |
| 可选 | `no_repeat_ngram_size` | `INT` | 1 ～ 12 |
| 可选 | `early_stopping` | `BOOLEAN` | 布尔值 |
| 输出 1 | `FULL_CAPTIONS` | `STRING` | 文本 |
| 输出 2 | `CAPTIONS` | `STRING` | 列表 |

<a name="node-200"></a>

### String to Text

工作流标识 `String to Text`　·　菜单 `WAS Suite/Text/Operations`

```mermaid
flowchart LR
    N["String to Text"]
    A["string · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
