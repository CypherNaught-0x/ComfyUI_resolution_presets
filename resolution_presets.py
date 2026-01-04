"""
ComfyUI Resolution Presets Node
Provides resolution presets for various AI image generation models
"""

# Resolution presets for different models
RESOLUTION_PRESETS = {
    "Qwen Image": {
        "1:1": (1328, 1328),
        "16:9": (1664, 928),
        "9:16": (928, 1664),
        "4:3": (1472, 1140),
        "3:4": (1140, 1472),
        "3:2": (1584, 1056),
        "2:3": (1056, 1584),
    },
    "SDXL": {
        "1:1": (1024, 1024),
        "16:9": (1344, 768),
        "9:16": (768, 1344),
        "4:3": (1152, 896),
        "3:4": (896, 1152),
        "3:2": (1216, 832),
        "2:3": (832, 1216),
        "21:9": (1536, 640),
        "9:21": (640, 1536),
    },
    "Flux": {
        "1:1": (1024, 1024),
        "16:9": (1344, 768),
        "9:16": (768, 1344),
        "4:3": (1152, 896),
        "3:4": (896, 1152),
        "3:2": (1216, 832),
        "2:3": (832, 1216),
        "21:9": (1536, 640),
        "9:21": (640, 1536),
        "2:1": (1408, 704),
        "1:2": (704, 1408),
    },
    "SD 1.5": {
        "1:1": (512, 512),
        "16:9": (682, 384),
        "9:16": (384, 682),
        "4:3": (608, 456),
        "3:4": (456, 608),
        "3:2": (624, 416),
        "2:3": (416, 624),
    },
}


class ResolutionPresets:
    """
    A ComfyUI node that provides resolution presets for various AI models.
    Outputs the selected ratio, width, height, and model name.
    """

    @classmethod
    def INPUT_TYPES(cls):
        """Define the input parameters for the node."""
        models = list(RESOLUTION_PRESETS.keys())

        # Collect all unique aspect ratios across all models
        all_ratios = set()
        for model_presets in RESOLUTION_PRESETS.values():
            all_ratios.update(model_presets.keys())

        # Sort ratios for better UX
        sorted_ratios = sorted(all_ratios, key=lambda x: (
            float(x.split(':')[0]) / float(x.split(':')[1])
        ))

        return {
            "required": {
                "model": (models, {
                    "default": models[0]
                }),
                "aspect_ratio": (sorted_ratios, {
                    "default": "1:1"
                }),
            },
        }

    RETURN_TYPES = ("STRING", "INT", "INT", "STRING")
    RETURN_NAMES = ("ratio", "width", "height", "model_name")
    FUNCTION = "get_resolution"
    CATEGORY = "image/resolution"

    def get_resolution(self, model, aspect_ratio):
        """
        Get the resolution preset for the selected model and aspect ratio.

        Args:
            model: The AI model name
            aspect_ratio: The desired aspect ratio

        Returns:
            tuple: (ratio, width, height, model_name)
        """
        if model not in RESOLUTION_PRESETS:
            raise ValueError(f"Model '{model}' not found in presets")

        model_presets = RESOLUTION_PRESETS[model]

        if aspect_ratio not in model_presets:
            # Provide helpful error message
            available_ratios = ", ".join(sorted(model_presets.keys()))
            raise ValueError(
                f"Aspect ratio '{aspect_ratio}' is not available for {model}. "
                f"Available ratios: {available_ratios}"
            )

        width, height = model_presets[aspect_ratio]

        return (aspect_ratio, width, height, model)


class ResolutionPresetsAdvanced:
    """
    Advanced resolution presets node with additional options for custom scaling.
    """

    @classmethod
    def INPUT_TYPES(cls):
        """Define the input parameters for the advanced node."""
        models = list(RESOLUTION_PRESETS.keys())

        # Collect all unique aspect ratios across all models
        all_ratios = set()
        for model_presets in RESOLUTION_PRESETS.values():
            all_ratios.update(model_presets.keys())

        # Sort ratios for better UX
        sorted_ratios = sorted(all_ratios, key=lambda x: (
            float(x.split(':')[0]) / float(x.split(':')[1])
        ))

        return {
            "required": {
                "model": (models, {
                    "default": models[0]
                }),
                "aspect_ratio": (sorted_ratios, {
                    "default": "1:1"
                }),
                "scale_multiplier": ("FLOAT", {
                    "default": 1.0,
                    "min": 0.25,
                    "max": 4.0,
                    "step": 0.05,
                    "display": "slider"
                }),
            },
        }

    RETURN_TYPES = ("STRING", "INT", "INT", "STRING", "INT")
    RETURN_NAMES = ("ratio", "width", "height", "model_name", "total_pixels")
    FUNCTION = "get_resolution"
    CATEGORY = "image/resolution"

    def get_resolution(self, model, aspect_ratio, scale_multiplier):
        """
        Get the resolution preset with optional scaling.

        Args:
            model: The AI model name
            aspect_ratio: The desired aspect ratio
            scale_multiplier: Multiplier for scaling the resolution

        Returns:
            tuple: (ratio, width, height, model_name, total_pixels)
        """
        if model not in RESOLUTION_PRESETS:
            raise ValueError(f"Model '{model}' not found in presets")

        model_presets = RESOLUTION_PRESETS[model]

        if aspect_ratio not in model_presets:
            # Provide helpful error message
            available_ratios = ", ".join(sorted(model_presets.keys()))
            raise ValueError(
                f"Aspect ratio '{aspect_ratio}' is not available for {model}. "
                f"Available ratios: {available_ratios}"
            )

        base_width, base_height = model_presets[aspect_ratio]

        # Apply scaling and ensure dimensions are multiples of 8 (common requirement for diffusion models)
        width = int(base_width * scale_multiplier)
        height = int(base_height * scale_multiplier)

        # Round to nearest multiple of 8
        width = (width // 8) * 8
        height = (height // 8) * 8

        total_pixels = width * height

        return (aspect_ratio, width, height, model, total_pixels)


# Node class mappings for ComfyUI
NODE_CLASS_MAPPINGS = {
    "ResolutionPresets": ResolutionPresets,
    "ResolutionPresetsAdvanced": ResolutionPresetsAdvanced,
}

# Human-readable names for the nodes
NODE_DISPLAY_NAME_MAPPINGS = {
    "ResolutionPresets": "Resolution Presets",
    "ResolutionPresetsAdvanced": "Resolution Presets (Advanced)",
}
