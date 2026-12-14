# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Create Morph Image](#node-1) | `Create Morph Image` | 10 / 0 | `IMAGE` · `STRING` |
| [Create Morph Image from Path](#node-2) | `Create Morph Image from Path` | 10 / 0 | `STRING` |
| [Create Video from Path](#node-3) | `Create Video from Path` | 8 / 0 | `STRING` |
| [Video Dump Frames](#node-4) | `Video Dump Frames` | 5 / 0 | `STRING` · `NUMBER` |
| [Write to GIF](#node-5) | `Write to GIF` | 8 / 0 | `IMAGE` · `STRING` |
| [Write to Video](#node-6) | `Write to Video` | 8 / 0 | `IMAGE` · `STRING` |
| [CLIPTextEncode (NSP)](#node-7) | `CLIPTextEncode (NSP)` | 5 / 0 | `CONDITIONING` · `STRING` |
| [Debug Number to Console](#node-8) | `Debug Number to Console` | 2 / 0 | `NUMBER` |
| [Dictionary to Console](#node-9) | `Dictionary to Console` | 2 / 0 | `DICT` |
| [Export API](#node-10) | `Export API` | 6 / 0 | 执行终点 |

<a name="node-1"></a>

### Create Morph Image

工作流标识 `Create Morph Image`　·　菜单 `WAS Suite/Animation`

```mermaid
flowchart LR
    N["Create Morph Image"]
    A["image_a · IMAGE<br/>image_b · IMAGE<br/>transition_frames · INT<br/>still_image_delay_ms · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["image_a_pass · IMAGE<br/>image_b_pass · IMAGE<br/>filepath_text · STRING<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_a` | `IMAGE` | 图像批次 |
| 必填 | `image_b` | `IMAGE` | 图像批次 |
| 必填 | `transition_frames` | `INT` | 2 ～ 60 |
| 必填 | `still_image_delay_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `duration_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `loops` | `INT` | 0 ～ 100 |
| 必填 | `max_size` | `INT` | 128 ～ 1280 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `filetype` | `COMBO` | 下拉选项 |
| 输出 1 | `image_a_pass` | `IMAGE` | 图像批次 |
| 输出 2 | `image_b_pass` | `IMAGE` | 图像批次 |
| 输出 3 | `filepath_text` | `STRING` | 文本 |
| 输出 4 | `filename_text` | `STRING` | 文本 |

<a name="node-2"></a>

### Create Morph Image from Path

工作流标识 `Create Morph Image from Path`　·　菜单 `WAS Suite/Animation`

```mermaid
flowchart LR
    N["Create Morph Image from Path"]
    A["transition_frames · INT<br/>still_image_delay_ms · FLOAT<br/>duration_ms · FLOAT<br/>loops · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["filepath_text · STRING<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `transition_frames` | `INT` | 2 ～ 60 |
| 必填 | `still_image_delay_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `duration_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `loops` | `INT` | 0 ～ 100 |
| 必填 | `max_size` | `INT` | 128 ～ 1280 |
| 必填 | `input_path` | `STRING` | 文本 |
| 必填 | `input_pattern` | `STRING` | 文本 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `filetype` | `COMBO` | 下拉选项 |
| 输出 1 | `filepath_text` | `STRING` | 文本 |
| 输出 2 | `filename_text` | `STRING` | 文本 |

<a name="node-3"></a>

### Create Video from Path

工作流标识 `Create Video from Path`　·　菜单 `WAS Suite/Animation`

```mermaid
flowchart LR
    N["Create Video from Path"]
    A["transition_frames · INT<br/>image_delay_sec · FLOAT<br/>fps · INT<br/>max_size · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["filepath_text · STRING<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `transition_frames` | `INT` | 0 ～ 120 |
| 必填 | `image_delay_sec` | `FLOAT` | 0.01 ～ 60000.0 |
| 必填 | `fps` | `INT` | 1 ～ 60.0 |
| 必填 | `max_size` | `INT` | 128 ～ 1920 |
| 必填 | `input_path` | `STRING` | 文本 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `codec` | `COMBO` | 下拉选项 |
| 输出 1 | `filepath_text` | `STRING` | 文本 |
| 输出 2 | `filename_text` | `STRING` | 文本 |

<a name="node-4"></a>

### Video Dump Frames

工作流标识 `Video Dump Frames`　·　菜单 `WAS Suite/Animation`

```mermaid
flowchart LR
    N["Video Dump Frames"]
    A["video_path · STRING<br/>output_path · STRING<br/>prefix · STRING<br/>filenumber_digits · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["output_path · STRING<br/>processed_count · NUMBER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_path` | `STRING` | 文本 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `prefix` | `STRING` | 文本 |
| 必填 | `filenumber_digits` | `INT` | -1 ～ 8 |
| 必填 | `extension` | `COMBO` | 下拉选项 |
| 输出 1 | `output_path` | `STRING` | 文本 |
| 输出 2 | `processed_count` | `NUMBER` | — |

<a name="node-5"></a>

### Write to GIF

工作流标识 `Write to GIF`　·　菜单 `WAS Suite/Animation/Writer`

```mermaid
flowchart LR
    N["Write to GIF"]
    A["image · IMAGE<br/>transition_frames · INT<br/>image_delay_ms · FLOAT<br/>duration_ms · FLOAT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["image_pass · IMAGE<br/>filepath_text · STRING<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `transition_frames` | `INT` | 2 ～ 60 |
| 必填 | `image_delay_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `duration_ms` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `loops` | `INT` | 0 ～ 100 |
| 必填 | `max_size` | `INT` | 128 ～ 1280 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 输出 1 | `image_pass` | `IMAGE` | 图像批次 |
| 输出 2 | `filepath_text` | `STRING` | 文本 |
| 输出 3 | `filename_text` | `STRING` | 文本 |

<a name="node-6"></a>

### Write to Video

工作流标识 `Write to Video`　·　菜单 `WAS Suite/Animation/Writer`

```mermaid
flowchart LR
    N["Write to Video"]
    A["image · IMAGE<br/>transition_frames · INT<br/>image_delay_sec · FLOAT<br/>fps · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["IMAGE_PASS · IMAGE<br/>filepath_text · STRING<br/>filename_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `transition_frames` | `INT` | 0 ～ 120 |
| 必填 | `image_delay_sec` | `FLOAT` | 0.1 ～ 60000.0 |
| 必填 | `fps` | `INT` | 1 ～ 60.0 |
| 必填 | `max_size` | `INT` | 128 ～ 1920 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename` | `STRING` | 文本 |
| 必填 | `codec` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE_PASS` | `IMAGE` | 图像批次 |
| 输出 2 | `filepath_text` | `STRING` | 文本 |
| 输出 3 | `filename_text` | `STRING` | 文本 |

<a name="node-7"></a>

### CLIPTextEncode (NSP)

工作流标识 `CLIPTextEncode (NSP)`　·　菜单 `WAS Suite/Conditioning`

```mermaid
flowchart LR
    N["CLIPTextEncode (NSP)"]
    A["mode · COMBO<br/>noodle_key · STRING<br/>seed · INT<br/>text · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING<br/>parsed_text · STRING<br/>raw_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `Noodle Soup Prompts` / `Wildcards` |
| 必填 | `noodle_key` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 2 | `parsed_text` | `STRING` | 文本 |
| 输出 3 | `raw_text` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-8"></a>

### Debug Number to Console

工作流标识 `Debug Number to Console`　·　菜单 `WAS Suite/Debug`

```mermaid
flowchart LR
    N["Debug Number to Console"]
    A["number · NUMBER<br/>label · STRING"] -->|必填| N
    N -->|输出| Z["NUMBER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 必填 | `label` | `STRING` | 文本 |
| 输出 1 | `NUMBER` | `NUMBER` | — |

可作为工作流执行终点。

<a name="node-9"></a>

### Dictionary to Console

工作流标识 `Dictionary to Console`　·　菜单 `WAS Suite/Debug`

```mermaid
flowchart LR
    N["Dictionary to Console"]
    A["dictionary · DICT<br/>label · STRING"] -->|必填| N
    N -->|输出| Z["DICT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dictionary` | `DICT` | — |
| 必填 | `label` | `STRING` | 文本 |
| 输出 1 | `DICT` | `DICT` | — |

可作为工作流执行终点。

<a name="node-10"></a>

### Export API

工作流标识 `Export API`　·　菜单 `WAS Suite/Debug`

```mermaid
flowchart LR
    N["Export API"]
    A["save_prompt_api · COMBO<br/>output_path · STRING<br/>filename_prefix · STRING<br/>filename_delimiter · STRING<br/>另有 2 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `save_prompt_api` | `COMBO` | 下拉选项 |
| 必填 | `output_path` | `STRING` | 文本 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `filename_delimiter` | `STRING` | 文本 |
| 必填 | `filename_number_padding` | `INT` | 2 ～ 9 |
| 必填 | `parse_text_tokens` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
