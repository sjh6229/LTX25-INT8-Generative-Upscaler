# Notices and modifications

## LTX 2.5 components

LTX 2.5, its model architecture, model weights, and the Pixel Spatial Upscaler IC-LoRA are provided by Lightricks Ltd. under the LTX-2.x Community License. Official sources:

- https://huggingface.co/Lightricks/LTX-2.5
- https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler
- https://github.com/Lightricks/LTX-2

The complete applicable license is included as `LICENSE.md`.

## Changes in this package

This package is an independently assembled ComfyUI workflow and helper, created from a blank graph using public ComfyUI and ComfyUI-LTXVideo node interfaces. It does not contain model weights.

The following files were created for this package:

- `LTX25-INT8-Generative-Upscaler-v1.0.0.json`: new compact video-upscaling graph
- `custom_nodes/ltx25_int8_upscale_core/__init__.py`: local cache loader and audio-latent freeze helper
- `custom_nodes/ltx25_int8_upscale_core/ltx25_int8_empty_conditioning.safetensors`: empty-prompt conditioning generated from `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors`, then saved in BF16 for runtime use without a text encoder

The workflow selects the official INT8 ConvRot transformer and official `x2` Pixel Spatial Upscaler IC-LoRA, adds automatic source-video analysis and `/64` canvas sizing, uses an 8-step distilled sigma schedule, decodes video in tiles, and restores the source audio.

The cached conditioning file has been modified from the encoder output by serialization into a standalone runtime cache. It is distributed under the included LTX-2.x Community License.

## Other runtime dependencies

- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- ComfyUI-LTXVideo: https://github.com/Lightricks/ComfyUI-LTXVideo
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes

Those projects are not bundled and remain subject to their own licenses.
