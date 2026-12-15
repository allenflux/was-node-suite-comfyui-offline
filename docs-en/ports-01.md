# WAS Node Suite · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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
| [Export API](#node-10) | `Export API` | 6 / 0 | Output node |

<a name="node-1"></a>

### Create Morph Image

Workflow ID `Create Morph Image` · Menu `WAS Suite/Animation`

![Create Morph Image · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_a` | `IMAGE` | Image batch |
| Required | `image_b` | `IMAGE` | Image batch |
| Required | `transition_frames` | `INT` | 2 to 60 |
| Required | `still_image_delay_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `duration_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `loops` | `INT` | 0 to 100 |
| Required | `max_size` | `INT` | 128 to 1280 |
| Required | `output_path` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Required | `filetype` | `COMBO` | Dropdown |
| Output 1 | `image_a_pass` | `IMAGE` | Image batch |
| Output 2 | `image_b_pass` | `IMAGE` | Image batch |
| Output 3 | `filepath_text` | `STRING` | Text |
| Output 4 | `filename_text` | `STRING` | Text |

<a name="node-2"></a>

### Create Morph Image from Path

Workflow ID `Create Morph Image from Path` · Menu `WAS Suite/Animation`

![Create Morph Image from Path · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `transition_frames` | `INT` | 2 to 60 |
| Required | `still_image_delay_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `duration_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `loops` | `INT` | 0 to 100 |
| Required | `max_size` | `INT` | 128 to 1280 |
| Required | `input_path` | `STRING` | Text |
| Required | `input_pattern` | `STRING` | Text |
| Required | `output_path` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Required | `filetype` | `COMBO` | Dropdown |
| Output 1 | `filepath_text` | `STRING` | Text |
| Output 2 | `filename_text` | `STRING` | Text |

<a name="node-3"></a>

### Create Video from Path

Workflow ID `Create Video from Path` · Menu `WAS Suite/Animation`

![Create Video from Path · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `transition_frames` | `INT` | 0 to 120 |
| Required | `image_delay_sec` | `FLOAT` | 0.01 to 60000.0 |
| Required | `fps` | `INT` | 1 to 60.0 |
| Required | `max_size` | `INT` | 128 to 1920 |
| Required | `input_path` | `STRING` | Text |
| Required | `output_path` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Required | `codec` | `COMBO` | Dropdown |
| Output 1 | `filepath_text` | `STRING` | Text |
| Output 2 | `filename_text` | `STRING` | Text |

<a name="node-4"></a>

### Video Dump Frames

Workflow ID `Video Dump Frames` · Menu `WAS Suite/Animation`

![Video Dump Frames · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_path` | `STRING` | Text |
| Required | `output_path` | `STRING` | Text |
| Required | `prefix` | `STRING` | Text |
| Required | `filenumber_digits` | `INT` | -1 to 8 |
| Required | `extension` | `COMBO` | Dropdown |
| Output 1 | `output_path` | `STRING` | Text |
| Output 2 | `processed_count` | `NUMBER` | — |

<a name="node-5"></a>

### Write to GIF

Workflow ID `Write to GIF` · Menu `WAS Suite/Animation/Writer`

![Write to GIF · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `transition_frames` | `INT` | 2 to 60 |
| Required | `image_delay_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `duration_ms` | `FLOAT` | 0.1 to 60000.0 |
| Required | `loops` | `INT` | 0 to 100 |
| Required | `max_size` | `INT` | 128 to 1280 |
| Required | `output_path` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Output 1 | `image_pass` | `IMAGE` | Image batch |
| Output 2 | `filepath_text` | `STRING` | Text |
| Output 3 | `filename_text` | `STRING` | Text |

<a name="node-6"></a>

### Write to Video

Workflow ID `Write to Video` · Menu `WAS Suite/Animation/Writer`

![Write to Video · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `transition_frames` | `INT` | 0 to 120 |
| Required | `image_delay_sec` | `FLOAT` | 0.1 to 60000.0 |
| Required | `fps` | `INT` | 1 to 60.0 |
| Required | `max_size` | `INT` | 128 to 1920 |
| Required | `output_path` | `STRING` | Text |
| Required | `filename` | `STRING` | Text |
| Required | `codec` | `COMBO` | Dropdown |
| Output 1 | `IMAGE_PASS` | `IMAGE` | Image batch |
| Output 2 | `filepath_text` | `STRING` | Text |
| Output 3 | `filename_text` | `STRING` | Text |

<a name="node-7"></a>

### CLIPTextEncode (NSP)

Workflow ID `CLIPTextEncode (NSP)` · Menu `WAS Suite/Conditioning`

![CLIPTextEncode (NSP) · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `Noodle Soup Prompts` / `Wildcards` |
| Required | `noodle_key` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 2 | `parsed_text` | `STRING` | Text |
| Output 3 | `raw_text` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-8"></a>

### Debug Number to Console

Workflow ID `Debug Number to Console` · Menu `WAS Suite/Debug`

![Debug Number to Console · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `number` | `NUMBER` | — |
| Required | `label` | `STRING` | Text |
| Output 1 | `NUMBER` | `NUMBER` | — |

This node can serve as a workflow output.

<a name="node-9"></a>

### Dictionary to Console

Workflow ID `Dictionary to Console` · Menu `WAS Suite/Debug`

![Dictionary to Console · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dictionary` | `DICT` | — |
| Required | `label` | `STRING` | Text |
| Output 1 | `DICT` | `DICT` | — |

This node can serve as a workflow output.

<a name="node-10"></a>

### Export API

Workflow ID `Export API` · Menu `WAS Suite/Debug`

![Export API · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `save_prompt_api` | `COMBO` | Dropdown |
| Required | `output_path` | `STRING` | Text |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `filename_delimiter` | `STRING` | Text |
| Required | `filename_number_padding` | `INT` | 2 to 9 |
| Required | `parse_text_tokens` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

[Node index](nodes.md) · [Next](ports-02.md)
