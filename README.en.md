# WAS Node Suite

[简体中文](README.md) · English

## About

Combine image captioning, text-guided segmentation, and masked cropping. Use a keyword from a BLIP caption to select an object with CLIPSeg.

**Features**

- Image captioning and visual question answering with BLIP
- Text-guided masks with CLIPSeg
- Independent crop and padding controls for each edge

<details>
<summary>Supported options for common parameters</summary>

- [BLIP Analyze Image](docs-en/ports-20.md#node-199) · `mode`  
  `caption` · `interrogate`

</details>

<a name="catalog"></a>

[Browse all 220 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Segment and crop a subject by keyword</summary>

1. Load and caption an image.
2. Choose a keyword for the object.
3. Segment the object by text.
4. Crop along the mask boundary.

Nodes · [BLIP Analyze Image](docs-en/ports-20.md#node-199) · [CLIPSeg Masking](docs-en/ports-07.md#node-70) · [Bounded Image Crop with Mask](docs-en/ports-05.md#node-43)

![Segment and crop a subject by keyword (Chinese diagram)](docs-cn/art/workflow.svg)

![BLIP Analyze Image wiring diagram](docs-cn/art/node-199.svg)

</details>

<details>
<summary>Convert HSL to hex</summary>

The HSL value `hsl(120, 100%, 50%)` is converted to hexadecimal RGB.

Example node · [HSL to Hex](docs-en/ports-22.md#node-219)

![Convert HSL to hex](docs-cn/art/node-219.svg)

</details>

## ComfyUI workflow

[Convert HSL to hex · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/131-hsl-to-hex.json)

The preview should contain `#00FF00`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install was-node-suite-comfyui-offline@3.0.8 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `CLIPSeg Masking`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
