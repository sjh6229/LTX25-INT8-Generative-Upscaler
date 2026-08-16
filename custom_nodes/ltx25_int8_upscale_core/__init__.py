"""Small local helpers for the LTX-2.5 INT8 generative upscaler workflow.

The helpers perform no network access, command execution, or file writes.
Covered LTX-2.5-derived data is distributed under the license in the release root.
"""

import hashlib
from pathlib import Path

import safetensors
import torch


HERE = Path(__file__).resolve().parent
CONDITIONING_FILE = HERE / "ltx25_int8_empty_conditioning.safetensors"


class LTX25CachedEmptyConditioning:
    """Load one independently generated empty embedding for both CFG branches."""

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}

    RETURN_TYPES = ("CONDITIONING", "CONDITIONING")
    RETURN_NAMES = ("positive", "negative")
    FUNCTION = "load"
    CATEGORY = "conditioning/ltx25-upscale"

    @classmethod
    def IS_CHANGED(cls):
        return hashlib.sha256(CONDITIONING_FILE.read_bytes()).hexdigest()

    def load(self):
        with safetensors.safe_open(
            CONDITIONING_FILE, framework="pt", device="cpu"
        ) as handle:
            tensor = handle.get_tensor("conditioning_data_0")
            metadata = handle.metadata() or {}

        options = {
            "pooled_output": None,
            "unprocessed_ltxav_embeds": metadata.get(
                "unprocessed_ltxav_embeds", "true"
            ).lower()
            == "true",
        }
        positive = [[tensor, options.copy()]]
        negative = [[tensor, options.copy()]]
        return positive, negative


class LTX25FreezeAudioLatent:
    """Freeze the encoded source-audio latent without creating unused ref tokens."""

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"audio_latent": ("LATENT",)}}

    RETURN_TYPES = ("LATENT",)
    RETURN_NAMES = ("frozen_audio",)
    FUNCTION = "freeze"
    CATEGORY = "latent/ltx25-upscale"

    def freeze(self, audio_latent):
        latent = audio_latent["samples"]
        if latent.ndim != 4:
            raise ValueError(f"Expected a 4D audio latent, got shape {tuple(latent.shape)}")

        frozen = audio_latent.copy()
        batch, _, frames, _ = latent.shape
        frozen["noise_mask"] = torch.zeros(
            (batch, 1, frames, 1), dtype=torch.float32, device=latent.device
        )
        return (frozen,)


NODE_CLASS_MAPPINGS = {
    "LTX25CachedEmptyConditioning": LTX25CachedEmptyConditioning,
    "LTX25FreezeAudioLatent": LTX25FreezeAudioLatent,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "LTX25CachedEmptyConditioning": "LTX-2.5 Cached Empty Conditioning",
    "LTX25FreezeAudioLatent": "LTX-2.5 Freeze Source Audio",
}
