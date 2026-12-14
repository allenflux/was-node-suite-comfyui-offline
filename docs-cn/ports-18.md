# was-node-suite-comfyui · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Size to Number](#node-171) | `Image Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Latent Size to Number](#node-172) | `Latent Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Operation](#node-173) | `Number Operation` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number to Float](#node-174) | `Number to Float` | 1 / 0 | `FLOAT` |
| [Number to Int](#node-175) | `Number to Int` | 1 / 0 | `INT` |
| [Number to Seed](#node-176) | `Number to Seed` | 1 / 0 | `SEED` |
| [Number to String](#node-177) | `Number to String` | 1 / 0 | `STRING` |
| [Number to Text](#node-178) | `Number to Text` | 1 / 0 | `STRING` |
| [KSampler (WAS)](#node-179) | `KSampler (WAS)` | 10 / 0 | `LATENT` |
| [KSampler Cycle](#node-180) | `KSampler Cycle` | 18 / 21 | `LATENT` |

<a name="node-171"></a>

### Image Size to Number

工作流标识 `Image Size to Number`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Image Size to Number"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["width_num · NUMBER<br/>height_num · NUMBER<br/>width_float · FLOAT<br/>height_float · FLOAT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `width_num` | `NUMBER` | — |
| 输出 2 | `height_num` | `NUMBER` | — |
| 输出 3 | `width_float` | `FLOAT` | 浮点数 |
| 输出 4 | `height_float` | `FLOAT` | 浮点数 |
| 输出 5 | `width_int` | `INT` | 整数 |
| 输出 6 | `height_int` | `INT` | 整数 |

<a name="node-172"></a>

### Latent Size to Number

工作流标识 `Latent Size to Number`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Latent Size to Number"]
    A["samples · LATENT"] -->|必填| N
    N -->|输出| Z["tensor_w_num · NUMBER<br/>tensor_h_num · NUMBER<br/>tensor_w_float · FLOAT<br/>tensor_h_float · FLOAT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `tensor_w_num` | `NUMBER` | — |
| 输出 2 | `tensor_h_num` | `NUMBER` | — |
| 输出 3 | `tensor_w_float` | `FLOAT` | 浮点数 |
| 输出 4 | `tensor_h_float` | `FLOAT` | 浮点数 |
| 输出 5 | `tensor_w_int` | `INT` | 整数 |
| 输出 6 | `tensor_h_int` | `INT` | 整数 |

<a name="node-173"></a>

### Number Operation

工作流标识 `Number Operation`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number Operation"]
    A["number_a · NUMBER<br/>number_b · NUMBER<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["NUMBER<br/>FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number_a` | `NUMBER` | — |
| 必填 | `number_b` | `NUMBER` | — |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 输出 1 | `NUMBER` | `NUMBER` | — |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-174"></a>

### Number to Float

工作流标识 `Number to Float`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number to Float"]
    A["number · NUMBER"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-175"></a>

### Number to Int

工作流标识 `Number to Int`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number to Int"]
    A["number · NUMBER"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-176"></a>

### Number to Seed

工作流标识 `Number to Seed`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number to Seed"]
    A["number · NUMBER"] -->|必填| N
    N -->|输出| Z["SEED"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 输出 1 | `SEED` | `SEED` | — |

<a name="node-177"></a>

### Number to String

工作流标识 `Number to String`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number to String"]
    A["number · NUMBER"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-178"></a>

### Number to Text

工作流标识 `Number to Text`　·　菜单 `WAS Suite/Number/Operations`

```mermaid
flowchart LR
    N["Number to Text"]
    A["number · NUMBER"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `number` | `NUMBER` | — |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-179"></a>

### KSampler (WAS)

工作流标识 `KSampler (WAS)`　·　菜单 `WAS Suite/Sampling`

```mermaid
flowchart LR
    N["KSampler (WAS)"]
    A["model · MODEL<br/>seed · SEED<br/>steps · INT<br/>cfg · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seed` | `SEED` | — |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-180"></a>

### KSampler Cycle

工作流标识 `KSampler Cycle`　·　菜单 `WAS Suite/Sampling`

```mermaid
flowchart LR
    N["KSampler Cycle"]
    A["model · MODEL<br/>seed · INT<br/>steps · INT<br/>cfg · FLOAT<br/>另有 14 项"] -->|必填| N
    B["secondary_model · MODEL<br/>secondary_start_cycle · INT<br/>upscale_model · UPSCALE_MODEL<br/>processor_model · UPSCALE_MODEL<br/>另有 17 项"] -->|可选| N
    N -->|输出| Z["latent(s) · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `tiled_vae` | `COMBO` | 下拉选项 |
| 必填 | `latent_upscale` | `COMBO` | 下拉选项 |
| 必填 | `upscale_factor` | `FLOAT` | 0.1 ～ 8.0 |
| 必填 | `upscale_cycles` | `INT` | 2 ～ 12 |
| 必填 | `starting_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cycle_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `scale_denoise` | `COMBO` | 下拉选项 |
| 必填 | `scale_sampling` | `COMBO` | 下拉选项 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `secondary_model` | `MODEL` | 扩散模型 |
| 可选 | `secondary_start_cycle` | `INT` | 2 ～ 16 |
| 可选 | `upscale_model` | `UPSCALE_MODEL` | — |
| 可选 | `processor_model` | `UPSCALE_MODEL` | — |
| 可选 | `pos_additive` | `CONDITIONING` | 条件数据 |
| 可选 | `neg_additive` | `CONDITIONING` | 条件数据 |
| 可选 | `pos_add_mode` | `COMBO` | 下拉选项 |
| 可选 | `pos_add_strength` | `FLOAT` | 0.01 ～ 1.0 |
| 可选 | `pos_add_strength_scaling` | `COMBO` | 下拉选项 |
| 可选 | `pos_add_strength_cutoff` | `FLOAT` | 0.01 ～ 10.0 |
| 可选 | `neg_add_mode` | `COMBO` | 下拉选项 |
| 可选 | `neg_add_strength` | `FLOAT` | 0.01 ～ 1.0 |
| 可选 | `neg_add_strength_scaling` | `COMBO` | 下拉选项 |
| 可选 | `neg_add_strength_cutoff` | `FLOAT` | 0.01 ～ 10.0 |
| 可选 | `sharpen_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `sharpen_radius` | `INT` | 1 ～ 12 |
| 可选 | `steps_scaling` | `COMBO` | 下拉选项 |
| 可选 | `steps_control` | `COMBO` | 下拉选项 |
| 可选 | `steps_scaling_value` | `INT` | 1 ～ 20 |
| 可选 | `steps_cutoff` | `INT` | 4 ～ 1000 |
| 可选 | `denoise_cutoff` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `latent(s)` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
