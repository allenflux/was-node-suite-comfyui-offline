# WAS Node Suite · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [WAS Suite/Animation](#group-1) (4)
- [WAS Suite/Animation/Writer](#group-2) (2)
- [WAS Suite/Conditioning](#group-3) (1)
- [WAS Suite/Debug](#group-4) (6)
- [WAS Suite/History](#group-5) (2)
- [WAS Suite/IO](#group-6) (8)
- [WAS Suite/Image](#group-7) (7)
- [WAS Suite/Image/AI](#group-8) (3)
- [WAS Suite/Image/Adjustment](#group-9) (3)
- [WAS Suite/Image/Analyze](#group-10) (3)
- [WAS Suite/Image/Bound](#group-11) (6)
- [WAS Suite/Image/Filter](#group-12) (17)
- [WAS Suite/Image/Generate](#group-13) (1)
- [WAS Suite/Image/Generate/Noise](#group-14) (5)
- [WAS Suite/Image/Masking](#group-15) (32)
- [WAS Suite/Image/Process](#group-16) (17)
- [WAS Suite/Image/Transform](#group-17) (7)
- [WAS Suite/Integer](#group-18) (1)
- [WAS Suite/Latent](#group-19) (2)
- [WAS Suite/Latent/Generate](#group-20) (1)
- [WAS Suite/Latent/Transform](#group-21) (2)
- [WAS Suite/Loaders](#group-22) (8)
- [WAS Suite/Loaders/Advanced](#group-23) (3)
- [WAS Suite/Logic](#group-24) (22)
- [WAS Suite/Number](#group-25) (6)
- [WAS Suite/Number/Functions](#group-26) (1)
- [WAS Suite/Number/Operations](#group-27) (8)
- [WAS Suite/Sampling](#group-28) (2)
- [WAS Suite/Text](#group-29) (18)
- [WAS Suite/Text/AI](#group-30) (1)
- [WAS Suite/Text/Operations](#group-31) (7)
- [WAS Suite/Text/Parse](#group-32) (2)
- [WAS Suite/Text/Search](#group-33) (5)
- [WAS Suite/Text/Tokens](#group-34) (3)
- [WAS Suite/Utilities](#group-35) (3)
- [image/transformation](#group-36) (1)

</details>

<a name="group-1"></a>

### WAS Suite/Animation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Morph Image](ports-01.md#node-1) | `Create Morph Image` | 10 / 0 | `IMAGE` · `STRING` |
| [Create Morph Image from Path](ports-01.md#node-2) | `Create Morph Image from Path` | 10 / 0 | `STRING` |
| [Create Video from Path](ports-01.md#node-3) | `Create Video from Path` | 8 / 0 | `STRING` |
| [Video Dump Frames](ports-01.md#node-4) | `Video Dump Frames` | 5 / 0 | `STRING` · `NUMBER` |

<a name="group-2"></a>

### WAS Suite/Animation/Writer

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Write to GIF](ports-01.md#node-5) | `Write to GIF` | 8 / 0 | `IMAGE` · `STRING` |
| [Write to Video](ports-01.md#node-6) | `Write to Video` | 8 / 0 | `IMAGE` · `STRING` |

<a name="group-3"></a>

### WAS Suite/Conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CLIPTextEncode (NSP)](ports-01.md#node-7) | `CLIPTextEncode (NSP)` | 5 / 0 | `CONDITIONING` · `STRING` |

<a name="group-4"></a>

### WAS Suite/Debug

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Debug Number to Console](ports-01.md#node-8) | `Debug Number to Console` | 2 / 0 | `NUMBER` |
| [Dictionary to Console](ports-01.md#node-9) | `Dictionary to Console` | 2 / 0 | `DICT` |
| [Export API](ports-01.md#node-10) | `Export API` | 6 / 0 | Output node |
| [Image Bounds to Console](ports-02.md#node-11) | `Image Bounds to Console` | 2 / 0 | `IMAGE_BOUNDS` |
| [Samples Passthrough (Stat System)](ports-02.md#node-12) | `Samples Passthrough (Stat System)` | 1 / 0 | `LATENT` |
| [Text to Console](ports-02.md#node-13) | `Text to Console` | 2 / 0 | `STRING` |

<a name="group-5"></a>

### WAS Suite/History

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image History Loader](ports-02.md#node-14) | `Image History Loader` | 1 / 0 | `IMAGE` · `STRING` |
| [Text File History Loader](ports-02.md#node-15) | `Text File History Loader` | 2 / 0 | `STRING` · `DICT` |

<a name="group-6"></a>

### WAS Suite/IO

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Cache Node](ports-02.md#node-16) | `Cache Node` | 3 / 4 | `STRING` |
| [Image Load](ports-02.md#node-17) | `Image Load` | 2 / 1 | `IMAGE` · `MASK` · `STRING` |
| [Image Save](ports-02.md#node-18) | `Image Save` | 16 / 0 | `IMAGE` · `STRING` |
| [Image Send HTTP](ports-02.md#node-19) | `Image Send HTTP` | 4 / 1 | `INT` · `STRING` |
| [Load Cache](ports-02.md#node-20) | `Load Cache` | 3 / 0 | `LATENT` · `IMAGE` · `CONDITIONING` |
| [Load Image Batch](ports-03.md#node-21) | `Load Image Batch` | 7 / 1 | `IMAGE` · `STRING` |
| [Load Text File](ports-03.md#node-22) | `Load Text File` | 2 / 0 | `STRING` · `DICT` |
| [Save Text File](ports-03.md#node-23) | `Save Text File` | 5 / 3 | Output node |

<a name="group-7"></a>

### WAS Suite/Image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Batch](ports-03.md#node-24) | `Image Batch` | 0 / 4 | `IMAGE` |
| [Image Blank](ports-03.md#node-25) | `Image Blank` | 5 / 0 | `IMAGE` |
| [Image Blend](ports-03.md#node-26) | `Image Blend` | 3 / 0 | `IMAGE` |
| [Image Blend by Mask](ports-03.md#node-27) | `Image Blend by Mask` | 4 / 0 | `IMAGE` |
| [Image Blending Mode](ports-03.md#node-28) | `Image Blending Mode` | 4 / 0 | `IMAGE` |
| [Images to Linear](ports-03.md#node-29) | `Images to Linear` | 1 / 0 | `IMAGE` |
| [Images to RGB](ports-03.md#node-30) | `Images to RGB` | 1 / 0 | `IMAGE` |

<a name="group-8"></a>

### WAS Suite/Image/AI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Rembg (Remove Background)](ports-04.md#node-31) | `Image Rembg (Remove Background)` | 10 / 0 | `IMAGE` |
| [MiDaS Depth Approximation](ports-04.md#node-32) | `MiDaS Depth Approximation` | 4 / 1 | `IMAGE` |
| [MiDaS Mask Image](ports-04.md#node-33) | `MiDaS Mask Image` | 12 / 0 | `IMAGE` |

<a name="group-9"></a>

### WAS Suite/Image/Adjustment

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Levels Adjustment](ports-04.md#node-34) | `Image Levels Adjustment` | 4 / 0 | `IMAGE` |
| [Image Rotate Hue](ports-04.md#node-35) | `Image Rotate Hue` | 2 / 0 | `IMAGE` |
| [Image Shadows and Highlights](ports-04.md#node-36) | `Image Shadows and Highlights` | 8 / 0 | `IMAGE` |

<a name="group-10"></a>

### WAS Suite/Image/Analyze

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Analyze](ports-04.md#node-37) | `Image Analyze` | 2 / 0 | `IMAGE` |
| [Image Color Palette](ports-04.md#node-38) | `Image Color Palette` | 3 / 0 | `IMAGE` · `LIST` |
| [Image to Seed](ports-04.md#node-39) | `Image to Seed` | 1 / 0 | `INT` |

<a name="group-11"></a>

### WAS Suite/Image/Bound

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Bounded Image Blend](ports-04.md#node-40) | `Bounded Image Blend` | 5 / 0 | `IMAGE` |
| [Bounded Image Blend with Mask](ports-05.md#node-41) | `Bounded Image Blend with Mask` | 6 / 0 | `IMAGE` |
| [Bounded Image Crop](ports-05.md#node-42) | `Bounded Image Crop` | 2 / 0 | `IMAGE` |
| [Bounded Image Crop with Mask](ports-05.md#node-43) | `Bounded Image Crop with Mask` | 6 / 1 | `IMAGE` · `IMAGE_BOUNDS` |
| [Image Bounds](ports-05.md#node-44) | `Image Bounds` | 1 / 0 | `IMAGE_BOUNDS` |
| [Inset Image Bounds](ports-05.md#node-45) | `Inset Image Bounds` | 5 / 0 | `IMAGE_BOUNDS` |

<a name="group-12"></a>

### WAS Suite/Image/Filter

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Bloom Filter](ports-05.md#node-46) | `Image Bloom Filter` | 3 / 0 | `IMAGE` |
| [Image Canny Filter](ports-05.md#node-47) | `Image Canny Filter` | 4 / 0 | `IMAGE` |
| [Image Chromatic Aberration](ports-05.md#node-48) | `Image Chromatic Aberration` | 6 / 0 | `IMAGE` |
| [Image Dragan Photography Filter](ports-05.md#node-49) | `Image Dragan Photography Filter` | 9 / 0 | `IMAGE` |
| [Image Edge Detection Filter](ports-05.md#node-50) | `Image Edge Detection Filter` | 2 / 0 | `IMAGE` |
| [Image fDOF Filter](ports-06.md#node-51) | `Image fDOF Filter` | 5 / 0 | `IMAGE` |
| [Image Film Grain](ports-06.md#node-52) | `Image Film Grain` | 5 / 0 | `IMAGE` |
| [Image Filter Adjustments](ports-06.md#node-53) | `Image Filter Adjustments` | 9 / 0 | `IMAGE` |
| [Image Gradient Map](ports-06.md#node-54) | `Image Gradient Map` | 3 / 0 | `IMAGE` |
| [Image High Pass Filter](ports-06.md#node-55) | `Image High Pass Filter` | 5 / 0 | `IMAGE` |
| [Image Lucy Sharpen](ports-06.md#node-56) | `Image Lucy Sharpen` | 3 / 0 | `IMAGE` |
| [Image Median Filter](ports-06.md#node-57) | `Image Median Filter` | 4 / 0 | `IMAGE` |
| [Image Monitor Effects Filter](ports-06.md#node-58) | `Image Monitor Effects Filter` | 4 / 0 | `IMAGE` |
| [Image Nova Filter](ports-06.md#node-59) | `Image Nova Filter` | 3 / 0 | `IMAGE` |
| [Image SSAO (Ambient Occlusion)](ports-06.md#node-60) | `Image SSAO (Ambient Occlusion)` | 8 / 0 | `IMAGE` |
| [Image SSDO (Direct Occlusion)](ports-07.md#node-61) | `Image SSDO (Direct Occlusion)` | 6 / 0 | `IMAGE` |
| [Image Style Filter](ports-07.md#node-62) | `Image Style Filter` | 2 / 0 | `IMAGE` |

<a name="group-13"></a>

### WAS Suite/Image/Generate

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Generate Gradient](ports-07.md#node-63) | `Image Generate Gradient` | 5 / 0 | `IMAGE` |

<a name="group-14"></a>

### WAS Suite/Image/Generate/Noise

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Perlin Noise](ports-07.md#node-64) | `Image Perlin Noise` | 6 / 0 | `IMAGE` |
| [Image Perlin Power Fractal](ports-07.md#node-65) | `Image Perlin Power Fractal` | 8 / 0 | `IMAGE` |
| [Image Power Noise](ports-07.md#node-66) | `Image Power Noise` | 6 / 0 | `IMAGE` |
| [Image to Noise](ports-07.md#node-67) | `Image to Noise` | 7 / 0 | `IMAGE` |
| [Image Voronoi Noise Filter](ports-07.md#node-68) | `Image Voronoi Noise Filter` | 5 / 2 | `IMAGE` |

<a name="group-15"></a>

### WAS Suite/Image/Masking

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CLIPSeg Batch Masking](ports-07.md#node-69) | `CLIPSeg Batch Masking` | 4 / 8 | `IMAGE` · `MASK` |
| [CLIPSeg Masking](ports-07.md#node-70) | `CLIPSeg Masking` | 2 / 1 | `MASK` · `IMAGE` |
| [Convert Masks to Images](ports-08.md#node-71) | `Convert Masks to Images` | 1 / 0 | `IMAGE` |
| [Image to Latent Mask](ports-08.md#node-72) | `Image to Latent Mask` | 2 / 0 | `MASK` |
| [Mask Arbitrary Region](ports-08.md#node-73) | `Mask Arbitrary Region` | 3 / 0 | `MASK` |
| [Mask Batch](ports-08.md#node-74) | `Mask Batch` | 0 / 4 | `MASK` |
| [Mask Batch to Mask](ports-08.md#node-75) | `Mask Batch to Mask` | 2 / 0 | `MASK` |
| [Mask Ceiling Region](ports-08.md#node-76) | `Mask Ceiling Region` | 1 / 0 | `MASK` |
| [Mask Crop Dominant Region](ports-08.md#node-77) | `Mask Crop Dominant Region` | 2 / 0 | `MASK` |
| [Mask Crop Minority Region](ports-08.md#node-78) | `Mask Crop Minority Region` | 2 / 0 | `MASK` |
| [Mask Crop Region](ports-08.md#node-79) | `Mask Crop Region` | 3 / 0 | `MASK` · `CROP_DATA` · `INT` |
| [Mask Dilate Region](ports-08.md#node-80) | `Mask Dilate Region` | 2 / 0 | `MASK` |
| [Mask Dominant Region](ports-09.md#node-81) | `Mask Dominant Region` | 2 / 0 | `MASK` |
| [Mask Erode Region](ports-09.md#node-82) | `Mask Erode Region` | 2 / 0 | `MASK` |
| [Mask Fill Holes](ports-09.md#node-83) | `Mask Fill Holes` | 1 / 0 | `MASK` |
| [Mask Floor Region](ports-09.md#node-84) | `Mask Floor Region` | 1 / 0 | `MASK` |
| [Mask Gaussian Region](ports-09.md#node-85) | `Mask Gaussian Region` | 2 / 0 | `MASK` |
| [Mask Invert](ports-09.md#node-86) | `Mask Invert` | 1 / 0 | `MASK` |
| [Mask Minority Region](ports-09.md#node-87) | `Mask Minority Region` | 2 / 0 | `MASK` |
| [Mask Paste Region](ports-09.md#node-88) | `Mask Paste Region` | 5 / 0 | `MASK` |
| [Mask Rect Area](ports-09.md#node-89) | `Mask Rect Area` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](ports-09.md#node-90) | `Mask Rect Area (Advanced)` | 7 / 0 | `MASK` |
| [Mask Smooth Region](ports-10.md#node-91) | `Mask Smooth Region` | 2 / 0 | `MASK` |
| [Mask Threshold Region](ports-10.md#node-92) | `Mask Threshold Region` | 3 / 0 | `MASK` |
| [Masks Add](ports-10.md#node-93) | `Masks Add` | 2 / 0 | `MASK` |
| [Masks Combine Batch](ports-10.md#node-94) | `Masks Combine Batch` | 1 / 0 | `MASK` |
| [Masks Combine Regions](ports-10.md#node-95) | `Masks Combine Regions` | 2 / 4 | `MASK` |
| [Masks Subtract](ports-10.md#node-96) | `Masks Subtract` | 2 / 0 | `MASK` |
| [SAM Image Mask](ports-10.md#node-97) | `SAM Image Mask` | 3 / 0 | `IMAGE` · `MASK` |
| [SAM Model Loader](ports-10.md#node-98) | `SAM Model Loader` | 1 / 0 | `SAM_MODEL` |
| [SAM Parameters](ports-10.md#node-99) | `SAM Parameters` | 2 / 0 | `SAM_PARAMETERS` |
| [SAM Parameters Combine](ports-10.md#node-100) | `SAM Parameters Combine` | 2 / 0 | `SAM_PARAMETERS` |

<a name="group-16"></a>

### WAS Suite/Image/Process

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Grid Image](ports-11.md#node-101) | `Create Grid Image` | 9 / 0 | `IMAGE` |
| [Create Grid Image from Batch](ports-11.md#node-102) | `Create Grid Image from Batch` | 7 / 0 | `IMAGE` |
| [Image Crop Face](ports-11.md#node-103) | `Image Crop Face` | 3 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Location](ports-11.md#node-104) | `Image Crop Location` | 5 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Square Location](ports-11.md#node-105) | `Image Crop Square Location` | 4 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Mix RGB Channels](ports-11.md#node-106) | `Image Mix RGB Channels` | 3 / 0 | `IMAGE` |
| [Image Paste Crop](ports-11.md#node-107) | `Image Paste Crop` | 5 / 0 | `IMAGE` |
| [Image Paste Crop by Location](ports-11.md#node-108) | `Image Paste Crop by Location` | 8 / 0 | `IMAGE` |
| [Image Paste Face](ports-11.md#node-109) | `Image Paste Face` | 5 / 0 | `IMAGE` |
| [Image Pixelate](ports-11.md#node-110) | `Image Pixelate` | 7 / 3 | `IMAGE` |
| [Image Remove Background (Alpha)](ports-12.md#node-111) | `Image Remove Background (Alpha)` | 4 / 0 | `IMAGE` |
| [Image Remove Color](ports-12.md#node-112) | `Image Remove Color` | 8 / 0 | `IMAGE` |
| [Image Seamless Texture](ports-12.md#node-113) | `Image Seamless Texture` | 4 / 0 | `IMAGE` |
| [Image Select Channel](ports-12.md#node-114) | `Image Select Channel` | 2 / 0 | `IMAGE` |
| [Image Select Color](ports-12.md#node-115) | `Image Select Color` | 5 / 0 | `IMAGE` |
| [Image Threshold](ports-12.md#node-116) | `Image Threshold` | 2 / 0 | `IMAGE` |
| [Image Tiled](ports-12.md#node-117) | `Image Tiled` | 2 / 0 | `IMAGE` |

<a name="group-17"></a>

### WAS Suite/Image/Transform

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Displacement Warp](ports-12.md#node-118) | `Image Displacement Warp` | 3 / 0 | `IMAGE` |
| [Image Flip](ports-12.md#node-119) | `Image Flip` | 2 / 0 | `IMAGE` |
| [Image Padding](ports-12.md#node-120) | `Image Padding` | 7 / 0 | `IMAGE` |
| [Image Resize](ports-13.md#node-121) | `Image Resize` | 7 / 0 | `IMAGE` |
| [Image Rotate](ports-13.md#node-122) | `Image Rotate` | 4 / 0 | `IMAGE` |
| [Image Stitch](ports-13.md#node-123) | `Image Stitch` | 4 / 0 | `IMAGE` |
| [Image Transpose](ports-13.md#node-124) | `Image Transpose` | 8 / 0 | `IMAGE` |

<a name="group-18"></a>

### WAS Suite/Integer

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Integer place counter](ports-13.md#node-125) | `Integer place counter` | 1 / 0 | `INT` |

<a name="group-19"></a>

### WAS Suite/Latent

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Blend Latents](ports-13.md#node-126) | `Blend Latents` | 4 / 0 | `LATENT` |
| [Latent Batch](ports-13.md#node-127) | `Latent Batch` | 0 / 4 | `LATENT` |

<a name="group-20"></a>

### WAS Suite/Latent/Generate

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Latent Noise Injection](ports-13.md#node-128) | `Latent Noise Injection` | 2 / 0 | `LATENT` |

<a name="group-21"></a>

### WAS Suite/Latent/Transform

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Latent Upscale by Factor (WAS)](ports-13.md#node-129) | `Latent Upscale by Factor (WAS)` | 4 / 0 | `LATENT` |
| [Tensor Batch to Image](ports-13.md#node-130) | `Tensor Batch to Image` | 2 / 0 | `IMAGE` |

<a name="group-22"></a>

### WAS Suite/Loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BLIP Model Loader](ports-14.md#node-131) | `BLIP Model Loader` | 3 / 0 | `BLIP_MODEL` |
| [Checkpoint Loader (Simple)](ports-14.md#node-132) | `Checkpoint Loader (Simple)` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [CLIPSeg Model Loader](ports-14.md#node-133) | `CLIPSeg Model Loader` | 1 / 0 | `CLIPSEG_MODEL` |
| [Load Lora](ports-14.md#node-134) | `Load Lora` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [Lora Loader](ports-14.md#node-135) | `Lora Loader` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [MiDaS Model Loader](ports-14.md#node-136) | `MiDaS Model Loader` | 1 / 0 | `MIDAS_MODEL` |
| [unCLIP Checkpoint Loader](ports-14.md#node-137) | `unCLIP Checkpoint Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Upscale Model Loader](ports-14.md#node-138) | `Upscale Model Loader` | 1 / 0 | `UPSCALE_MODEL` · `STRING` |

<a name="group-23"></a>

### WAS Suite/Loaders/Advanced

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Checkpoint Loader](ports-14.md#node-139) | `Checkpoint Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Hub Model Down-Loader](ports-14.md#node-140) | `Diffusers Hub Model Down-Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Model Loader](ports-15.md#node-141) | `Diffusers Model Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |

<a name="group-24"></a>

### WAS Suite/Logic

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Boolean To Text](ports-15.md#node-142) | `Boolean To Text` | 1 / 0 | `STRING` |
| [CLIP Input Switch](ports-15.md#node-143) | `CLIP Input Switch` | 3 / 0 | `CLIP` |
| [CLIP Vision Input Switch](ports-15.md#node-144) | `CLIP Vision Input Switch` | 3 / 0 | `CLIP_VISION` |
| [Conditioning Input Switch](ports-15.md#node-145) | `Conditioning Input Switch` | 3 / 0 | `CONDITIONING` |
| [Control Net Model Input Switch](ports-15.md#node-146) | `Control Net Model Input Switch` | 3 / 0 | `CONTROL_NET` |
| [Image Aspect Ratio](ports-15.md#node-147) | `Image Aspect Ratio` | 0 / 3 | `NUMBER` · `FLOAT` · `STRING` |
| [Image Input Switch](ports-15.md#node-148) | `Image Input Switch` | 3 / 0 | `IMAGE` |
| [Latent Input Switch](ports-15.md#node-149) | `Latent Input Switch` | 3 / 0 | `LATENT` |
| [Logic Boolean](ports-15.md#node-150) | `Logic Boolean` | 1 / 0 | `BOOLEAN` · `NUMBER` · `INT` … |
| [Logic Boolean Primitive](ports-16.md#node-151) | `Logic Boolean Primitive` | 1 / 0 | `BOOLEAN` |
| [Logic Comparison AND](ports-16.md#node-152) | `Logic Comparison AND` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison OR](ports-16.md#node-153) | `Logic Comparison OR` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison XOR](ports-16.md#node-154) | `Logic Comparison XOR` | 2 / 0 | `BOOLEAN` |
| [Logic NOT](ports-16.md#node-155) | `Logic NOT` | 1 / 0 | `BOOLEAN` |
| [Lora Input Switch](ports-16.md#node-156) | `Lora Input Switch` | 5 / 0 | `MODEL` · `CLIP` |
| [Model Input Switch](ports-16.md#node-157) | `Model Input Switch` | 3 / 0 | `MODEL` |
| [Number Input Condition](ports-16.md#node-158) | `Number Input Condition` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Input Switch](ports-16.md#node-159) | `Number Input Switch` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Text Contains](ports-16.md#node-160) | `Text Contains` | 2 / 1 | `BOOLEAN` |
| [Text Input Switch](ports-17.md#node-161) | `Text Input Switch` | 3 / 0 | `STRING` |
| [Upscale Model Switch](ports-17.md#node-162) | `Upscale Model Switch` | 3 / 0 | `UPSCALE_MODEL` |
| [VAE Input Switch](ports-17.md#node-163) | `VAE Input Switch` | 3 / 0 | `VAE` |

<a name="group-25"></a>

### WAS Suite/Number

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Constant Number](ports-17.md#node-164) | `Constant Number` | 2 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number Counter](ports-17.md#node-165) | `Number Counter` | 5 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number PI](ports-17.md#node-166) | `Number PI` | 0 / 0 | `NUMBER` · `FLOAT` |
| [Random Number](ports-17.md#node-167) | `Random Number` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Seed](ports-17.md#node-168) | `Seed` | 1 / 0 | `SEED` · `NUMBER` · `FLOAT` … |
| [True Random.org Number Generator](ports-17.md#node-169) | `True Random.org Number Generator` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |

<a name="group-26"></a>

### WAS Suite/Number/Functions

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Number Multiple Of](ports-17.md#node-170) | `Number Multiple Of` | 2 / 0 | `NUMBER` · `FLOAT` · `INT` |

<a name="group-27"></a>

### WAS Suite/Number/Operations

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Size to Number](ports-18.md#node-171) | `Image Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Latent Size to Number](ports-18.md#node-172) | `Latent Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Operation](ports-18.md#node-173) | `Number Operation` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number to Float](ports-18.md#node-174) | `Number to Float` | 1 / 0 | `FLOAT` |
| [Number to Int](ports-18.md#node-175) | `Number to Int` | 1 / 0 | `INT` |
| [Number to Seed](ports-18.md#node-176) | `Number to Seed` | 1 / 0 | `SEED` |
| [Number to String](ports-18.md#node-177) | `Number to String` | 1 / 0 | `STRING` |
| [Number to Text](ports-18.md#node-178) | `Number to Text` | 1 / 0 | `STRING` |

<a name="group-28"></a>

### WAS Suite/Sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [KSampler (WAS)](ports-18.md#node-179) | `KSampler (WAS)` | 10 / 0 | `LATENT` |
| [KSampler Cycle](ports-18.md#node-180) | `KSampler Cycle` | 18 / 21 | `LATENT` |

<a name="group-29"></a>

### WAS Suite/Text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Prompt Multiple Styles Selector](ports-19.md#node-181) | `Prompt Multiple Styles Selector` | 4 / 0 | `STRING` |
| [Prompt Styles Selector](ports-19.md#node-182) | `Prompt Styles Selector` | 1 / 0 | `STRING` |
| [Text Concatenate](ports-19.md#node-183) | `Text Concatenate` | 2 / 4 | `STRING` |
| [Text Dictionary Convert](ports-19.md#node-184) | `Text Dictionary Convert` | 1 / 0 | `DICT` |
| [Text Dictionary Get](ports-19.md#node-185) | `Text Dictionary Get` | 2 / 1 | `STRING` |
| [Text Dictionary Keys](ports-19.md#node-186) | `Text Dictionary Keys` | 1 / 0 | `LIST` |
| [Text Dictionary New](ports-19.md#node-187) | `Text Dictionary New` | 2 / 8 | `DICT` |
| [Text Dictionary To Text](ports-19.md#node-188) | `Text Dictionary To Text` | 1 / 0 | `STRING` |
| [Text Dictionary Update](ports-19.md#node-189) | `Text Dictionary Update` | 2 / 2 | `DICT` |
| [Text List](ports-19.md#node-190) | `Text List` | 0 / 7 | `LIST` |
| [Text List Concatenate](ports-20.md#node-191) | `Text List Concatenate` | 0 / 4 | `LIST` |
| [Text List to Text](ports-20.md#node-192) | `Text List to Text` | 2 / 0 | `STRING` |
| [Text Load Line From File](ports-20.md#node-193) | `Text Load Line From File` | 5 / 1 | `STRING` · `DICT` |
| [Text Multiline](ports-20.md#node-194) | `Text Multiline` | 1 / 0 | `STRING` |
| [Text Multiline (Code Compatible)](ports-20.md#node-195) | `Text Multiline (Code Compatible)` | 1 / 0 | `STRING` |
| [Text Random Line](ports-20.md#node-196) | `Text Random Line` | 2 / 0 | `STRING` |
| [Text Random Prompt](ports-20.md#node-197) | `Text Random Prompt` | 1 / 0 | `STRING` |
| [Text String](ports-20.md#node-198) | `Text String` | 1 / 3 | `STRING` |

<a name="group-30"></a>

### WAS Suite/Text/AI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BLIP Analyze Image](ports-20.md#node-199) | `BLIP Analyze Image` | 4 / 5 | `STRING` |

<a name="group-31"></a>

### WAS Suite/Text/Operations

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [String to Text](ports-20.md#node-200) | `String to Text` | 1 / 0 | `STRING` |
| [Text Shuffle](ports-21.md#node-201) | `Text Shuffle` | 3 / 0 | `STRING` |
| [Text Sort](ports-21.md#node-202) | `Text Sort` | 2 / 0 | `STRING` |
| [Text String Truncate](ports-21.md#node-203) | `Text String Truncate` | 4 / 3 | `STRING` |
| [Text to Conditioning](ports-21.md#node-204) | `Text to Conditioning` | 2 / 0 | `CONDITIONING` |
| [Text to Number](ports-21.md#node-205) | `Text to Number` | 1 / 0 | `NUMBER` |
| [Text to String](ports-21.md#node-206) | `Text to String` | 1 / 0 | `STRING` |

<a name="group-32"></a>

### WAS Suite/Text/Parse

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Parse A1111 Embeddings](ports-21.md#node-207) | `Text Parse A1111 Embeddings` | 1 / 0 | `STRING` |
| [Text Parse Noodle Soup Prompts](ports-21.md#node-208) | `Text Parse Noodle Soup Prompts` | 4 / 0 | `STRING` |

<a name="group-33"></a>

### WAS Suite/Text/Search

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Compare](ports-21.md#node-209) | `Text Compare` | 4 / 0 | `STRING` · `BOOLEAN` · `NUMBER` |
| [Text Find](ports-21.md#node-210) | `Text Find` | 3 / 0 | `BOOLEAN` |
| [Text Find and Replace](ports-22.md#node-211) | `Text Find and Replace` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Find and Replace by Dictionary](ports-22.md#node-212) | `Text Find and Replace by Dictionary` | 4 / 0 | `STRING` |
| [Text Find and Replace Input](ports-22.md#node-213) | `Text Find and Replace Input` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |

<a name="group-34"></a>

### WAS Suite/Text/Tokens

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Text Add Token by Input](ports-22.md#node-214) | `Text Add Token by Input` | 3 / 0 | Output node |
| [Text Add Tokens](ports-22.md#node-215) | `Text Add Tokens` | 2 / 0 | Output node |
| [Text Parse Tokens](ports-22.md#node-216) | `Text Parse Tokens` | 1 / 0 | `STRING` |

<a name="group-35"></a>

### WAS Suite/Utilities

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Bus Node](ports-22.md#node-217) | `Bus Node` | 0 / 6 | `BUS` · `MODEL` · `CLIP` … |
| [Hex to HSL](ports-22.md#node-218) | `Hex to HSL` | 1 / 1 | `INT` · `FLOAT` · `STRING` |
| [HSL to Hex](ports-22.md#node-219) | `HSL to Hex` | 1 / 0 | `STRING` |

<a name="group-36"></a>

### image/transformation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CLIPSEG2](ports-22.md#node-220) | `CLIPSEG2` | 3 / 1 | `IMAGE` |
