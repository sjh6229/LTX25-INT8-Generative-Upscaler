# LTX 2.5 INT8 Generative Video Upscaler

A compact ComfyUI workflow for generatively enlarging an existing video with the official LTX 2.5 Pixel Spatial Upscaler IC-LoRA and the INT8 ConvRot transformer.

This graph was assembled independently from a blank ComfyUI workflow. It is not a repack or modification of another community workflow.

## What is included

- One clean workflow JSON with four scale choices: `1.5x`, `2.0x`, `2.5x`, and `3.0x`
- A tiny local helper node for cached empty conditioning and source-audio freezing
- One cached empty conditioning tensor generated from the official LTX 2.5 INT8 text encoder
- The complete LTX-2.x Community License and modification notice

Model weights are not included.

## Runtime design

- No prompt or text encoder at runtime
- No separate image input
- Source frames, dimensions, frame count, FPS, bit depth, and audio are read automatically
- Output dimensions are rounded to multiples of 64
- Original audio is restored after tiled video decoding
- Distilled 8-step schedule, CFG 1, Euler ancestral sampling
- SageAttention patch for lower attention memory use

The Pixel Spatial Upscaler IC-LoRA is trained for `2x`. The `1.5x`, `2.5x`, and `3.0x` choices reuse the same adapter with a different target canvas and are therefore experimental. Higher multipliers cost substantially more VRAM and time and may invent detail.

## Requirements

- Recent ComfyUI with native LTX 2.5 nodes
- [ComfyUI-LTXVideo](https://github.com/Lightricks/ComfyUI-LTXVideo)
- [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
- NVIDIA GPU with working SageAttention support

Tested for graph loading on Windows with ComfyUI `0.31.0`, PyTorch `2.12.1+cu130`, Python `3.13.12`, and an RTX 5080 16 GB. The newly assembled graph was not rendered as part of this release build.

## Required models

Download the official files from:

- [LTX 2.5 model repository](https://huggingface.co/Lightricks/LTX-2.5)
- [LTX 2.5 Pixel Spatial Upscaler](https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Pixel-Spatial-Upscaler)

Place them as follows:

```text
ComfyUI/
  models/
    diffusion_models/
      ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors
    vae/
      ltx-2.5-video-vae-conv-bf16.safetensors
      ltx-2.5-audio-vae-bf16.safetensors
    loras/
      ltx-2.5-22b-ic-lora-pixel-spatial-upscaler-x2-1.0.safetensors
```

No text encoder is needed to run the workflow.

## Install

1. Copy `custom_nodes/ltx25_int8_upscale_core` to your ComfyUI `custom_nodes` directory.
2. Restart ComfyUI.
3. Open `LTX25-INT8-Generative-Upscaler-v1.0.0.json`.
4. Select a source video, choose a scale, and queue the graph.

Use a source with an audio track if you want audio preserved. LTX video latents work best when the source frame count follows `8n+1`.

## Default settings

| Setting | Value |
|---|---:|
| Scale | 2.0x |
| Steps | 8 |
| CFG | 1.0 |
| Sampler | Euler ancestral |
| IC-LoRA strength | 1.0 |
| Video VAE | Conv BF16 |
| Transformer | INT8 ConvRot |

## License and attribution

LTX 2.5 and the Pixel Spatial Upscaler are by Lightricks. The cached conditioning tensor is derived from the official LTX 2.5 text encoder, so this package is distributed with the complete [LTX-2.x Community License](LICENSE.md). Review that license before use or redistribution, including its commercial-use threshold and use restrictions.

See [NOTICE.md](NOTICE.md) for the exact modifications and provenance statement.
