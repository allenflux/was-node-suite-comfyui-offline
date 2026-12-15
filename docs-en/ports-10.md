# WAS Node Suite · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Smooth Region](#node-91) | `Mask Smooth Region` | 2 / 0 | `MASK` |
| [Mask Threshold Region](#node-92) | `Mask Threshold Region` | 3 / 0 | `MASK` |
| [Masks Add](#node-93) | `Masks Add` | 2 / 0 | `MASK` |
| [Masks Combine Batch](#node-94) | `Masks Combine Batch` | 1 / 0 | `MASK` |
| [Masks Combine Regions](#node-95) | `Masks Combine Regions` | 2 / 4 | `MASK` |
| [Masks Subtract](#node-96) | `Masks Subtract` | 2 / 0 | `MASK` |
| [SAM Image Mask](#node-97) | `SAM Image Mask` | 3 / 0 | `IMAGE` · `MASK` |
| [SAM Model Loader](#node-98) | `SAM Model Loader` | 1 / 0 | `SAM_MODEL` |
| [SAM Parameters](#node-99) | `SAM Parameters` | 2 / 0 | `SAM_PARAMETERS` |
| [SAM Parameters Combine](#node-100) | `SAM Parameters Combine` | 2 / 0 | `SAM_PARAMETERS` |

<a name="node-91"></a>

### Mask Smooth Region

Workflow ID `Mask Smooth Region` · Menu `WAS Suite/Image/Masking`

![Mask Smooth Region · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `sigma` | `FLOAT` | 0.0 to 128.0 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-92"></a>

### Mask Threshold Region

Workflow ID `Mask Threshold Region` · Menu `WAS Suite/Image/Masking`

![Mask Threshold Region · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `black_threshold` | `INT` | 0 to 255 |
| Required | `white_threshold` | `INT` | 0 to 255 |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-93"></a>

### Masks Add

Workflow ID `Masks Add` · Menu `WAS Suite/Image/Masking`

![Masks Add · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks_a` | `MASK` | Mask |
| Required | `masks_b` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-94"></a>

### Masks Combine Batch

Workflow ID `Masks Combine Batch` · Menu `WAS Suite/Image/Masking`

![Masks Combine Batch · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-95"></a>

### Masks Combine Regions

Workflow ID `Masks Combine Regions` · Menu `WAS Suite/Image/Masking`

![Masks Combine Regions · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask_a` | `MASK` | Mask |
| Required | `mask_b` | `MASK` | Mask |
| Optional | `mask_c` | `MASK` | Mask |
| Optional | `mask_d` | `MASK` | Mask |
| Optional | `mask_e` | `MASK` | Mask |
| Optional | `mask_f` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-96"></a>

### Masks Subtract

Workflow ID `Masks Subtract` · Menu `WAS Suite/Image/Masking`

![Masks Subtract · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks_a` | `MASK` | Mask |
| Required | `masks_b` | `MASK` | Mask |
| Output 1 | `MASKS` | `MASK` | Mask |

<a name="node-97"></a>

### SAM Image Mask

Workflow ID `SAM Image Mask` · Menu `WAS Suite/Image/Masking`

![SAM Image Mask · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sam_model` | `SAM_MODEL` | — |
| Required | `sam_parameters` | `SAM_PARAMETERS` | — |
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-98"></a>

### SAM Model Loader

Workflow ID `SAM Model Loader` · Menu `WAS Suite/Image/Masking`

![SAM Model Loader · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_size` | `COMBO` | Dropdown |
| Output 1 | `SAM_MODEL` | `SAM_MODEL` | — |

<a name="node-99"></a>

### SAM Parameters

Workflow ID `SAM Parameters` · Menu `WAS Suite/Image/Masking`

![SAM Parameters · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `points` | `STRING` | Text |
| Required | `labels` | `STRING` | Text |
| Output 1 | `SAM_PARAMETERS` | `SAM_PARAMETERS` | — |

<a name="node-100"></a>

### SAM Parameters Combine

Workflow ID `SAM Parameters Combine` · Menu `WAS Suite/Image/Masking`

![SAM Parameters Combine · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sam_parameters_a` | `SAM_PARAMETERS` | — |
| Required | `sam_parameters_b` | `SAM_PARAMETERS` | — |
| Output 1 | `SAM_PARAMETERS` | `SAM_PARAMETERS` | — |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
