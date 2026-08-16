# Validation report

Validation date: 2026-08-16

## Result

PASS — static structure, installed-node availability, required local model presence, helper behavior, cache format, privacy scan, license inclusion, and ComfyUI UI loading.

## Environment

- ComfyUI: `0.31.0`
- Frontend package: `1.48.7`
- Python: `3.13.12`
- PyTorch: `2.12.1+cu130`
- GPU: NVIDIA GeForce RTX 5080, 16 GB
- ComfyUI-LTXVideo revision: `ac4d99839020b983e956a8ab67ec38aec1b6e65a`
- ComfyUI-KJNodes revision: `2a19bbf0140743553d396d2ac49a2c73439195cc`

## Checks

- JSON parsed successfully
- 9 top-level nodes and 21 top-level links
- 5 fresh subgraphs containing 25 implementation nodes
- 4 UI groups
- All graph links resolve
- All required backend node types are available; `MarkdownNote` is a frontend-only UI node
- Both supplied helper nodes registered in the live ComfyUI instance
- Four required model files are present locally
- Conditioning cache loads as BF16 with shape `(1, 1, 6144)`
- Audio freeze helper produces a zero noise mask of the expected shape
- Workflow opened in ComfyUI with no missing-node warning
- The publisher-selected workflow file was used as the package source; its saved test input filename was cleared in the shared copy
- No personal path, username, input filename, output media, obsolete workflow name, or third-party workflow attribution was found in the release files
- Compared with the downloaded community workflow: different workflow ID, zero shared subgraph UUIDs, and different file hash
- Full LTX-2.x Community License dated August 11, 2026 is included

Packaged workflow SHA-256:

```text
3246BFE9A13FEB8A39CF54B08A207ABEB08B4D9B34EE5E52A20EEAFC751DA52F
```

Conditioning cache SHA-256:

```text
757B399C4C4BE591C5AB39D6CB36580B8FF36966C28DDF84726AFE608EA20667
```

## Not performed

No generation was queued and no render was performed on this newly assembled graph during packaging. Visual output quality and peak VRAM remain runtime checks for the publisher.
