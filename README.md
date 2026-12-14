<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="WAS Node Suite · 用关键词分割图中目标并沿遮罩裁剪"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/131-hsl-to-hex.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

覆盖图像描述、文本处理、语义分割、局部裁剪和潜空间混合。可以先用 BLIP 提取画面描述，再用 CLIPSeg 定位对象，沿遮罩边界裁剪或合成图像。

## 使用示例

![载入图片并提取描述 → 选取目标关键词 → 按文本分割目标 → 沿遮罩裁剪局部](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **3.0.8**　·　**220** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install was-node-suite-comfyui-offline@3.0.8 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Create Morph Image**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Create Morph Image](docs-cn/ports-01.md#node-1) | `Create Morph Image` | 10 / 0 | `IMAGE` · `STRING` |
| [Create Morph Image from Path](docs-cn/ports-01.md#node-2) | `Create Morph Image from Path` | 10 / 0 | `STRING` |
| [Create Video from Path](docs-cn/ports-01.md#node-3) | `Create Video from Path` | 8 / 0 | `STRING` |
| [Video Dump Frames](docs-cn/ports-01.md#node-4) | `Video Dump Frames` | 5 / 0 | `STRING` · `NUMBER` |
| [Write to GIF](docs-cn/ports-01.md#node-5) | `Write to GIF` | 8 / 0 | `IMAGE` · `STRING` |
| [Write to Video](docs-cn/ports-01.md#node-6) | `Write to Video` | 8 / 0 | `IMAGE` · `STRING` |
| [CLIPTextEncode (NSP)](docs-cn/ports-01.md#node-7) | `CLIPTextEncode (NSP)` | 5 / 0 | `CONDITIONING` · `STRING` |
| [Debug Number to Console](docs-cn/ports-01.md#node-8) | `Debug Number to Console` | 2 / 0 | `NUMBER` |
| [Dictionary to Console](docs-cn/ports-01.md#node-9) | `Dictionary to Console` | 2 / 0 | `DICT` |
| [Export API](docs-cn/ports-01.md#node-10) | `Export API` | 6 / 0 | 执行终点 |
| [Image Bounds to Console](docs-cn/ports-02.md#node-11) | `Image Bounds to Console` | 2 / 0 | `IMAGE_BOUNDS` |
| [Samples Passthrough (Stat System)](docs-cn/ports-02.md#node-12) | `Samples Passthrough (Stat System)` | 1 / 0 | `LATENT` |
| [Text to Console](docs-cn/ports-02.md#node-13) | `Text to Console` | 2 / 0 | `STRING` |
| [Image History Loader](docs-cn/ports-02.md#node-14) | `Image History Loader` | 1 / 0 | `IMAGE` · `STRING` |
| [Text File History Loader](docs-cn/ports-02.md#node-15) | `Text File History Loader` | 2 / 0 | `STRING` · `DICT` |
| [Cache Node](docs-cn/ports-02.md#node-16) | `Cache Node` | 3 / 4 | `STRING` |
| [Image Load](docs-cn/ports-02.md#node-17) | `Image Load` | 2 / 1 | `IMAGE` · `MASK` · `STRING` |
| [Image Save](docs-cn/ports-02.md#node-18) | `Image Save` | 16 / 0 | `IMAGE` · `STRING` |
| [Image Send HTTP](docs-cn/ports-02.md#node-19) | `Image Send HTTP` | 4 / 1 | `INT` · `STRING` |
| [Load Cache](docs-cn/ports-02.md#node-20) | `Load Cache` | 3 / 0 | `LATENT` · `IMAGE` · `CONDITIONING` |
| [Load Image Batch](docs-cn/ports-03.md#node-21) | `Load Image Batch` | 7 / 1 | `IMAGE` · `STRING` |
| [Load Text File](docs-cn/ports-03.md#node-22) | `Load Text File` | 2 / 0 | `STRING` · `DICT` |
| [Save Text File](docs-cn/ports-03.md#node-23) | `Save Text File` | 5 / 3 | 执行终点 |
| [Image Batch](docs-cn/ports-03.md#node-24) | `Image Batch` | 0 / 4 | `IMAGE` |
| [Image Blank](docs-cn/ports-03.md#node-25) | `Image Blank` | 5 / 0 | `IMAGE` |
| [Image Blend](docs-cn/ports-03.md#node-26) | `Image Blend` | 3 / 0 | `IMAGE` |
| [Image Blend by Mask](docs-cn/ports-03.md#node-27) | `Image Blend by Mask` | 4 / 0 | `IMAGE` |
| [Image Blending Mode](docs-cn/ports-03.md#node-28) | `Image Blending Mode` | 4 / 0 | `IMAGE` |
| [Images to Linear](docs-cn/ports-03.md#node-29) | `Images to Linear` | 1 / 0 | `IMAGE` |
| [Images to RGB](docs-cn/ports-03.md#node-30) | `Images to RGB` | 1 / 0 | `IMAGE` |
| [Image Rembg (Remove Background)](docs-cn/ports-04.md#node-31) | `Image Rembg (Remove Background)` | 10 / 0 | `IMAGE` |
| [MiDaS Depth Approximation](docs-cn/ports-04.md#node-32) | `MiDaS Depth Approximation` | 4 / 1 | `IMAGE` |
| [MiDaS Mask Image](docs-cn/ports-04.md#node-33) | `MiDaS Mask Image` | 12 / 0 | `IMAGE` |
| [Image Levels Adjustment](docs-cn/ports-04.md#node-34) | `Image Levels Adjustment` | 4 / 0 | `IMAGE` |
| [Image Rotate Hue](docs-cn/ports-04.md#node-35) | `Image Rotate Hue` | 2 / 0 | `IMAGE` |
| [Image Shadows and Highlights](docs-cn/ports-04.md#node-36) | `Image Shadows and Highlights` | 8 / 0 | `IMAGE` |
| [Image Analyze](docs-cn/ports-04.md#node-37) | `Image Analyze` | 2 / 0 | `IMAGE` |
| [Image Color Palette](docs-cn/ports-04.md#node-38) | `Image Color Palette` | 3 / 0 | `IMAGE` · `LIST` |
| [Image to Seed](docs-cn/ports-04.md#node-39) | `Image to Seed` | 1 / 0 | `INT` |
| [Bounded Image Blend](docs-cn/ports-04.md#node-40) | `Bounded Image Blend` | 5 / 0 | `IMAGE` |
| [Bounded Image Blend with Mask](docs-cn/ports-05.md#node-41) | `Bounded Image Blend with Mask` | 6 / 0 | `IMAGE` |
| [Bounded Image Crop](docs-cn/ports-05.md#node-42) | `Bounded Image Crop` | 2 / 0 | `IMAGE` |
| [Bounded Image Crop with Mask](docs-cn/ports-05.md#node-43) | `Bounded Image Crop with Mask` | 6 / 1 | `IMAGE` · `IMAGE_BOUNDS` |
| [Image Bounds](docs-cn/ports-05.md#node-44) | `Image Bounds` | 1 / 0 | `IMAGE_BOUNDS` |
| [Inset Image Bounds](docs-cn/ports-05.md#node-45) | `Inset Image Bounds` | 5 / 0 | `IMAGE_BOUNDS` |
| [Image Bloom Filter](docs-cn/ports-05.md#node-46) | `Image Bloom Filter` | 3 / 0 | `IMAGE` |
| [Image Canny Filter](docs-cn/ports-05.md#node-47) | `Image Canny Filter` | 4 / 0 | `IMAGE` |
| [Image Chromatic Aberration](docs-cn/ports-05.md#node-48) | `Image Chromatic Aberration` | 6 / 0 | `IMAGE` |
| [Image Dragan Photography Filter](docs-cn/ports-05.md#node-49) | `Image Dragan Photography Filter` | 9 / 0 | `IMAGE` |
| [Image Edge Detection Filter](docs-cn/ports-05.md#node-50) | `Image Edge Detection Filter` | 2 / 0 | `IMAGE` |
| [Image fDOF Filter](docs-cn/ports-06.md#node-51) | `Image fDOF Filter` | 5 / 0 | `IMAGE` |
| [Image Film Grain](docs-cn/ports-06.md#node-52) | `Image Film Grain` | 5 / 0 | `IMAGE` |
| [Image Filter Adjustments](docs-cn/ports-06.md#node-53) | `Image Filter Adjustments` | 9 / 0 | `IMAGE` |
| [Image Gradient Map](docs-cn/ports-06.md#node-54) | `Image Gradient Map` | 3 / 0 | `IMAGE` |
| [Image High Pass Filter](docs-cn/ports-06.md#node-55) | `Image High Pass Filter` | 5 / 0 | `IMAGE` |
| [Image Lucy Sharpen](docs-cn/ports-06.md#node-56) | `Image Lucy Sharpen` | 3 / 0 | `IMAGE` |
| [Image Median Filter](docs-cn/ports-06.md#node-57) | `Image Median Filter` | 4 / 0 | `IMAGE` |
| [Image Monitor Effects Filter](docs-cn/ports-06.md#node-58) | `Image Monitor Effects Filter` | 4 / 0 | `IMAGE` |
| [Image Nova Filter](docs-cn/ports-06.md#node-59) | `Image Nova Filter` | 3 / 0 | `IMAGE` |
| [Image SSAO (Ambient Occlusion)](docs-cn/ports-06.md#node-60) | `Image SSAO (Ambient Occlusion)` | 8 / 0 | `IMAGE` |
| [Image SSDO (Direct Occlusion)](docs-cn/ports-07.md#node-61) | `Image SSDO (Direct Occlusion)` | 6 / 0 | `IMAGE` |
| [Image Style Filter](docs-cn/ports-07.md#node-62) | `Image Style Filter` | 2 / 0 | `IMAGE` |
| [Image Generate Gradient](docs-cn/ports-07.md#node-63) | `Image Generate Gradient` | 5 / 0 | `IMAGE` |
| [Image Perlin Noise](docs-cn/ports-07.md#node-64) | `Image Perlin Noise` | 6 / 0 | `IMAGE` |
| [Image Perlin Power Fractal](docs-cn/ports-07.md#node-65) | `Image Perlin Power Fractal` | 8 / 0 | `IMAGE` |
| [Image Power Noise](docs-cn/ports-07.md#node-66) | `Image Power Noise` | 6 / 0 | `IMAGE` |
| [Image to Noise](docs-cn/ports-07.md#node-67) | `Image to Noise` | 7 / 0 | `IMAGE` |
| [Image Voronoi Noise Filter](docs-cn/ports-07.md#node-68) | `Image Voronoi Noise Filter` | 5 / 2 | `IMAGE` |
| [CLIPSeg Batch Masking](docs-cn/ports-07.md#node-69) | `CLIPSeg Batch Masking` | 4 / 8 | `IMAGE` · `MASK` |
| [CLIPSeg Masking](docs-cn/ports-07.md#node-70) | `CLIPSeg Masking` | 2 / 1 | `MASK` · `IMAGE` |
| [Convert Masks to Images](docs-cn/ports-08.md#node-71) | `Convert Masks to Images` | 1 / 0 | `IMAGE` |
| [Image to Latent Mask](docs-cn/ports-08.md#node-72) | `Image to Latent Mask` | 2 / 0 | `MASK` |
| [Mask Arbitrary Region](docs-cn/ports-08.md#node-73) | `Mask Arbitrary Region` | 3 / 0 | `MASK` |
| [Mask Batch](docs-cn/ports-08.md#node-74) | `Mask Batch` | 0 / 4 | `MASK` |
| [Mask Batch to Mask](docs-cn/ports-08.md#node-75) | `Mask Batch to Mask` | 2 / 0 | `MASK` |
| [Mask Ceiling Region](docs-cn/ports-08.md#node-76) | `Mask Ceiling Region` | 1 / 0 | `MASK` |
| [Mask Crop Dominant Region](docs-cn/ports-08.md#node-77) | `Mask Crop Dominant Region` | 2 / 0 | `MASK` |
| [Mask Crop Minority Region](docs-cn/ports-08.md#node-78) | `Mask Crop Minority Region` | 2 / 0 | `MASK` |
| [Mask Crop Region](docs-cn/ports-08.md#node-79) | `Mask Crop Region` | 3 / 0 | `MASK` · `CROP_DATA` · `INT` |
| [Mask Dilate Region](docs-cn/ports-08.md#node-80) | `Mask Dilate Region` | 2 / 0 | `MASK` |
| [Mask Dominant Region](docs-cn/ports-09.md#node-81) | `Mask Dominant Region` | 2 / 0 | `MASK` |
| [Mask Erode Region](docs-cn/ports-09.md#node-82) | `Mask Erode Region` | 2 / 0 | `MASK` |
| [Mask Fill Holes](docs-cn/ports-09.md#node-83) | `Mask Fill Holes` | 1 / 0 | `MASK` |
| [Mask Floor Region](docs-cn/ports-09.md#node-84) | `Mask Floor Region` | 1 / 0 | `MASK` |
| [Mask Gaussian Region](docs-cn/ports-09.md#node-85) | `Mask Gaussian Region` | 2 / 0 | `MASK` |
| [Mask Invert](docs-cn/ports-09.md#node-86) | `Mask Invert` | 1 / 0 | `MASK` |
| [Mask Minority Region](docs-cn/ports-09.md#node-87) | `Mask Minority Region` | 2 / 0 | `MASK` |
| [Mask Paste Region](docs-cn/ports-09.md#node-88) | `Mask Paste Region` | 5 / 0 | `MASK` |
| [Mask Rect Area](docs-cn/ports-09.md#node-89) | `Mask Rect Area` | 5 / 0 | `MASK` |
| [Mask Rect Area (Advanced)](docs-cn/ports-09.md#node-90) | `Mask Rect Area (Advanced)` | 7 / 0 | `MASK` |
| [Mask Smooth Region](docs-cn/ports-10.md#node-91) | `Mask Smooth Region` | 2 / 0 | `MASK` |
| [Mask Threshold Region](docs-cn/ports-10.md#node-92) | `Mask Threshold Region` | 3 / 0 | `MASK` |
| [Masks Add](docs-cn/ports-10.md#node-93) | `Masks Add` | 2 / 0 | `MASK` |
| [Masks Combine Batch](docs-cn/ports-10.md#node-94) | `Masks Combine Batch` | 1 / 0 | `MASK` |
| [Masks Combine Regions](docs-cn/ports-10.md#node-95) | `Masks Combine Regions` | 2 / 4 | `MASK` |
| [Masks Subtract](docs-cn/ports-10.md#node-96) | `Masks Subtract` | 2 / 0 | `MASK` |
| [SAM Image Mask](docs-cn/ports-10.md#node-97) | `SAM Image Mask` | 3 / 0 | `IMAGE` · `MASK` |
| [SAM Model Loader](docs-cn/ports-10.md#node-98) | `SAM Model Loader` | 1 / 0 | `SAM_MODEL` |
| [SAM Parameters](docs-cn/ports-10.md#node-99) | `SAM Parameters` | 2 / 0 | `SAM_PARAMETERS` |
| [SAM Parameters Combine](docs-cn/ports-10.md#node-100) | `SAM Parameters Combine` | 2 / 0 | `SAM_PARAMETERS` |
| [Create Grid Image](docs-cn/ports-11.md#node-101) | `Create Grid Image` | 9 / 0 | `IMAGE` |
| [Create Grid Image from Batch](docs-cn/ports-11.md#node-102) | `Create Grid Image from Batch` | 7 / 0 | `IMAGE` |
| [Image Crop Face](docs-cn/ports-11.md#node-103) | `Image Crop Face` | 3 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Location](docs-cn/ports-11.md#node-104) | `Image Crop Location` | 5 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Crop Square Location](docs-cn/ports-11.md#node-105) | `Image Crop Square Location` | 4 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Mix RGB Channels](docs-cn/ports-11.md#node-106) | `Image Mix RGB Channels` | 3 / 0 | `IMAGE` |
| [Image Paste Crop](docs-cn/ports-11.md#node-107) | `Image Paste Crop` | 5 / 0 | `IMAGE` |
| [Image Paste Crop by Location](docs-cn/ports-11.md#node-108) | `Image Paste Crop by Location` | 8 / 0 | `IMAGE` |
| [Image Paste Face](docs-cn/ports-11.md#node-109) | `Image Paste Face` | 5 / 0 | `IMAGE` |
| [Image Pixelate](docs-cn/ports-11.md#node-110) | `Image Pixelate` | 7 / 3 | `IMAGE` |
| [Image Remove Background (Alpha)](docs-cn/ports-12.md#node-111) | `Image Remove Background (Alpha)` | 4 / 0 | `IMAGE` |
| [Image Remove Color](docs-cn/ports-12.md#node-112) | `Image Remove Color` | 8 / 0 | `IMAGE` |
| [Image Seamless Texture](docs-cn/ports-12.md#node-113) | `Image Seamless Texture` | 4 / 0 | `IMAGE` |
| [Image Select Channel](docs-cn/ports-12.md#node-114) | `Image Select Channel` | 2 / 0 | `IMAGE` |
| [Image Select Color](docs-cn/ports-12.md#node-115) | `Image Select Color` | 5 / 0 | `IMAGE` |
| [Image Threshold](docs-cn/ports-12.md#node-116) | `Image Threshold` | 2 / 0 | `IMAGE` |
| [Image Tiled](docs-cn/ports-12.md#node-117) | `Image Tiled` | 2 / 0 | `IMAGE` |
| [Image Displacement Warp](docs-cn/ports-12.md#node-118) | `Image Displacement Warp` | 3 / 0 | `IMAGE` |
| [Image Flip](docs-cn/ports-12.md#node-119) | `Image Flip` | 2 / 0 | `IMAGE` |
| [Image Padding](docs-cn/ports-12.md#node-120) | `Image Padding` | 7 / 0 | `IMAGE` |
| [Image Resize](docs-cn/ports-13.md#node-121) | `Image Resize` | 7 / 0 | `IMAGE` |
| [Image Rotate](docs-cn/ports-13.md#node-122) | `Image Rotate` | 4 / 0 | `IMAGE` |
| [Image Stitch](docs-cn/ports-13.md#node-123) | `Image Stitch` | 4 / 0 | `IMAGE` |
| [Image Transpose](docs-cn/ports-13.md#node-124) | `Image Transpose` | 8 / 0 | `IMAGE` |
| [Integer place counter](docs-cn/ports-13.md#node-125) | `Integer place counter` | 1 / 0 | `INT` |
| [Blend Latents](docs-cn/ports-13.md#node-126) | `Blend Latents` | 4 / 0 | `LATENT` |
| [Latent Batch](docs-cn/ports-13.md#node-127) | `Latent Batch` | 0 / 4 | `LATENT` |
| [Latent Noise Injection](docs-cn/ports-13.md#node-128) | `Latent Noise Injection` | 2 / 0 | `LATENT` |
| [Latent Upscale by Factor (WAS)](docs-cn/ports-13.md#node-129) | `Latent Upscale by Factor (WAS)` | 4 / 0 | `LATENT` |
| [Tensor Batch to Image](docs-cn/ports-13.md#node-130) | `Tensor Batch to Image` | 2 / 0 | `IMAGE` |
| [BLIP Model Loader](docs-cn/ports-14.md#node-131) | `BLIP Model Loader` | 3 / 0 | `BLIP_MODEL` |
| [Checkpoint Loader (Simple)](docs-cn/ports-14.md#node-132) | `Checkpoint Loader (Simple)` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [CLIPSeg Model Loader](docs-cn/ports-14.md#node-133) | `CLIPSeg Model Loader` | 1 / 0 | `CLIPSEG_MODEL` |
| [Load Lora](docs-cn/ports-14.md#node-134) | `Load Lora` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [Lora Loader](docs-cn/ports-14.md#node-135) | `Lora Loader` | 5 / 0 | `MODEL` · `CLIP` · `STRING` |
| [MiDaS Model Loader](docs-cn/ports-14.md#node-136) | `MiDaS Model Loader` | 1 / 0 | `MIDAS_MODEL` |
| [unCLIP Checkpoint Loader](docs-cn/ports-14.md#node-137) | `unCLIP Checkpoint Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Upscale Model Loader](docs-cn/ports-14.md#node-138) | `Upscale Model Loader` | 1 / 0 | `UPSCALE_MODEL` · `STRING` |
| [Checkpoint Loader](docs-cn/ports-14.md#node-139) | `Checkpoint Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Hub Model Down-Loader](docs-cn/ports-14.md#node-140) | `Diffusers Hub Model Down-Loader` | 2 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Diffusers Model Loader](docs-cn/ports-15.md#node-141) | `Diffusers Model Loader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [Boolean To Text](docs-cn/ports-15.md#node-142) | `Boolean To Text` | 1 / 0 | `STRING` |
| [CLIP Input Switch](docs-cn/ports-15.md#node-143) | `CLIP Input Switch` | 3 / 0 | `CLIP` |
| [CLIP Vision Input Switch](docs-cn/ports-15.md#node-144) | `CLIP Vision Input Switch` | 3 / 0 | `CLIP_VISION` |
| [Conditioning Input Switch](docs-cn/ports-15.md#node-145) | `Conditioning Input Switch` | 3 / 0 | `CONDITIONING` |
| [Control Net Model Input Switch](docs-cn/ports-15.md#node-146) | `Control Net Model Input Switch` | 3 / 0 | `CONTROL_NET` |
| [Image Aspect Ratio](docs-cn/ports-15.md#node-147) | `Image Aspect Ratio` | 0 / 3 | `NUMBER` · `FLOAT` · `STRING` |
| [Image Input Switch](docs-cn/ports-15.md#node-148) | `Image Input Switch` | 3 / 0 | `IMAGE` |
| [Latent Input Switch](docs-cn/ports-15.md#node-149) | `Latent Input Switch` | 3 / 0 | `LATENT` |
| [Logic Boolean](docs-cn/ports-15.md#node-150) | `Logic Boolean` | 1 / 0 | `BOOLEAN` · `NUMBER` · `INT` … |
| [Logic Boolean Primitive](docs-cn/ports-16.md#node-151) | `Logic Boolean Primitive` | 1 / 0 | `BOOLEAN` |
| [Logic Comparison AND](docs-cn/ports-16.md#node-152) | `Logic Comparison AND` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison OR](docs-cn/ports-16.md#node-153) | `Logic Comparison OR` | 2 / 0 | `BOOLEAN` |
| [Logic Comparison XOR](docs-cn/ports-16.md#node-154) | `Logic Comparison XOR` | 2 / 0 | `BOOLEAN` |
| [Logic NOT](docs-cn/ports-16.md#node-155) | `Logic NOT` | 1 / 0 | `BOOLEAN` |
| [Lora Input Switch](docs-cn/ports-16.md#node-156) | `Lora Input Switch` | 5 / 0 | `MODEL` · `CLIP` |
| [Model Input Switch](docs-cn/ports-16.md#node-157) | `Model Input Switch` | 3 / 0 | `MODEL` |
| [Number Input Condition](docs-cn/ports-16.md#node-158) | `Number Input Condition` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Input Switch](docs-cn/ports-16.md#node-159) | `Number Input Switch` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Text Contains](docs-cn/ports-16.md#node-160) | `Text Contains` | 2 / 1 | `BOOLEAN` |
| [Text Input Switch](docs-cn/ports-17.md#node-161) | `Text Input Switch` | 3 / 0 | `STRING` |
| [Upscale Model Switch](docs-cn/ports-17.md#node-162) | `Upscale Model Switch` | 3 / 0 | `UPSCALE_MODEL` |
| [VAE Input Switch](docs-cn/ports-17.md#node-163) | `VAE Input Switch` | 3 / 0 | `VAE` |
| [Constant Number](docs-cn/ports-17.md#node-164) | `Constant Number` | 2 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number Counter](docs-cn/ports-17.md#node-165) | `Number Counter` | 5 / 1 | `NUMBER` · `FLOAT` · `INT` |
| [Number PI](docs-cn/ports-17.md#node-166) | `Number PI` | 0 / 0 | `NUMBER` · `FLOAT` |
| [Random Number](docs-cn/ports-17.md#node-167) | `Random Number` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Seed](docs-cn/ports-17.md#node-168) | `Seed` | 1 / 0 | `SEED` · `NUMBER` · `FLOAT` … |
| [True Random.org Number Generator](docs-cn/ports-17.md#node-169) | `True Random.org Number Generator` | 4 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Multiple Of](docs-cn/ports-17.md#node-170) | `Number Multiple Of` | 2 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Image Size to Number](docs-cn/ports-18.md#node-171) | `Image Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Latent Size to Number](docs-cn/ports-18.md#node-172) | `Latent Size to Number` | 1 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number Operation](docs-cn/ports-18.md#node-173) | `Number Operation` | 3 / 0 | `NUMBER` · `FLOAT` · `INT` |
| [Number to Float](docs-cn/ports-18.md#node-174) | `Number to Float` | 1 / 0 | `FLOAT` |
| [Number to Int](docs-cn/ports-18.md#node-175) | `Number to Int` | 1 / 0 | `INT` |
| [Number to Seed](docs-cn/ports-18.md#node-176) | `Number to Seed` | 1 / 0 | `SEED` |
| [Number to String](docs-cn/ports-18.md#node-177) | `Number to String` | 1 / 0 | `STRING` |
| [Number to Text](docs-cn/ports-18.md#node-178) | `Number to Text` | 1 / 0 | `STRING` |
| [KSampler (WAS)](docs-cn/ports-18.md#node-179) | `KSampler (WAS)` | 10 / 0 | `LATENT` |
| [KSampler Cycle](docs-cn/ports-18.md#node-180) | `KSampler Cycle` | 18 / 21 | `LATENT` |
| [Prompt Multiple Styles Selector](docs-cn/ports-19.md#node-181) | `Prompt Multiple Styles Selector` | 4 / 0 | `STRING` |
| [Prompt Styles Selector](docs-cn/ports-19.md#node-182) | `Prompt Styles Selector` | 1 / 0 | `STRING` |
| [Text Concatenate](docs-cn/ports-19.md#node-183) | `Text Concatenate` | 2 / 4 | `STRING` |
| [Text Dictionary Convert](docs-cn/ports-19.md#node-184) | `Text Dictionary Convert` | 1 / 0 | `DICT` |
| [Text Dictionary Get](docs-cn/ports-19.md#node-185) | `Text Dictionary Get` | 2 / 1 | `STRING` |
| [Text Dictionary Keys](docs-cn/ports-19.md#node-186) | `Text Dictionary Keys` | 1 / 0 | `LIST` |
| [Text Dictionary New](docs-cn/ports-19.md#node-187) | `Text Dictionary New` | 2 / 8 | `DICT` |
| [Text Dictionary To Text](docs-cn/ports-19.md#node-188) | `Text Dictionary To Text` | 1 / 0 | `STRING` |
| [Text Dictionary Update](docs-cn/ports-19.md#node-189) | `Text Dictionary Update` | 2 / 2 | `DICT` |
| [Text List](docs-cn/ports-19.md#node-190) | `Text List` | 0 / 7 | `LIST` |
| [Text List Concatenate](docs-cn/ports-20.md#node-191) | `Text List Concatenate` | 0 / 4 | `LIST` |
| [Text List to Text](docs-cn/ports-20.md#node-192) | `Text List to Text` | 2 / 0 | `STRING` |
| [Text Load Line From File](docs-cn/ports-20.md#node-193) | `Text Load Line From File` | 5 / 1 | `STRING` · `DICT` |
| [Text Multiline](docs-cn/ports-20.md#node-194) | `Text Multiline` | 1 / 0 | `STRING` |
| [Text Multiline (Code Compatible)](docs-cn/ports-20.md#node-195) | `Text Multiline (Code Compatible)` | 1 / 0 | `STRING` |
| [Text Random Line](docs-cn/ports-20.md#node-196) | `Text Random Line` | 2 / 0 | `STRING` |
| [Text Random Prompt](docs-cn/ports-20.md#node-197) | `Text Random Prompt` | 1 / 0 | `STRING` |
| [Text String](docs-cn/ports-20.md#node-198) | `Text String` | 1 / 3 | `STRING` |
| [BLIP Analyze Image](docs-cn/ports-20.md#node-199) | `BLIP Analyze Image` | 4 / 5 | `STRING` |
| [String to Text](docs-cn/ports-20.md#node-200) | `String to Text` | 1 / 0 | `STRING` |
| [Text Shuffle](docs-cn/ports-21.md#node-201) | `Text Shuffle` | 3 / 0 | `STRING` |
| [Text Sort](docs-cn/ports-21.md#node-202) | `Text Sort` | 2 / 0 | `STRING` |
| [Text String Truncate](docs-cn/ports-21.md#node-203) | `Text String Truncate` | 4 / 3 | `STRING` |
| [Text to Conditioning](docs-cn/ports-21.md#node-204) | `Text to Conditioning` | 2 / 0 | `CONDITIONING` |
| [Text to Number](docs-cn/ports-21.md#node-205) | `Text to Number` | 1 / 0 | `NUMBER` |
| [Text to String](docs-cn/ports-21.md#node-206) | `Text to String` | 1 / 0 | `STRING` |
| [Text Parse A1111 Embeddings](docs-cn/ports-21.md#node-207) | `Text Parse A1111 Embeddings` | 1 / 0 | `STRING` |
| [Text Parse Noodle Soup Prompts](docs-cn/ports-21.md#node-208) | `Text Parse Noodle Soup Prompts` | 4 / 0 | `STRING` |
| [Text Compare](docs-cn/ports-21.md#node-209) | `Text Compare` | 4 / 0 | `STRING` · `BOOLEAN` · `NUMBER` |
| [Text Find](docs-cn/ports-21.md#node-210) | `Text Find` | 3 / 0 | `BOOLEAN` |
| [Text Find and Replace](docs-cn/ports-22.md#node-211) | `Text Find and Replace` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Find and Replace by Dictionary](docs-cn/ports-22.md#node-212) | `Text Find and Replace by Dictionary` | 4 / 0 | `STRING` |
| [Text Find and Replace Input](docs-cn/ports-22.md#node-213) | `Text Find and Replace Input` | 3 / 0 | `STRING` · `NUMBER` · `FLOAT` … |
| [Text Add Token by Input](docs-cn/ports-22.md#node-214) | `Text Add Token by Input` | 3 / 0 | 执行终点 |
| [Text Add Tokens](docs-cn/ports-22.md#node-215) | `Text Add Tokens` | 2 / 0 | 执行终点 |
| [Text Parse Tokens](docs-cn/ports-22.md#node-216) | `Text Parse Tokens` | 1 / 0 | `STRING` |
| [Bus Node](docs-cn/ports-22.md#node-217) | `Bus Node` | 0 / 6 | `BUS` · `MODEL` · `CLIP` … |
| [Hex to HSL](docs-cn/ports-22.md#node-218) | `Hex to HSL` | 1 / 1 | `INT` · `FLOAT` · `STRING` |
| [HSL to Hex](docs-cn/ports-22.md#node-219) | `HSL to Hex` | 1 / 0 | `STRING` |
| [CLIPSEG2](docs-cn/ports-22.md#node-220) | `CLIPSEG2` | 3 / 1 | `IMAGE` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# was-node-suite-comfyui-offline

Offline-ready, memory-guarded repackaging of [was-node-suite-comfyui](https://github.com/ltdrdata/was-node-suite-comfyui) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`76` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `3` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `14` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
