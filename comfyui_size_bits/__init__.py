import io
import numpy as np
from PIL import Image

class ImagePNGSizeBits:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("INT",)
    RETURN_NAMES = ("bits",)
    FUNCTION = "calculate"
    CATEGORY = "utils/size"

    def calculate(self, image):
        # ComfyUI IMAGE is typically a torch tensor: [batch, height, width, channels]
        img = image[0].detach().cpu().numpy()

        # Convert float image in range 0..1 to uint8 in range 0..255
        img = np.clip(img * 255.0, 0, 255).astype(np.uint8)

        # Convert to PIL image
        if img.shape[-1] == 1:
            pil_img = Image.fromarray(img.squeeze(-1), mode="L")
        elif img.shape[-1] == 3:
            pil_img = Image.fromarray(img, mode="RGB")
        elif img.shape[-1] == 4:
            pil_img = Image.fromarray(img, mode="RGBA")
        else:
            raise ValueError(f"Unsupported channel count: {img.shape[-1]}")

        # Encode to PNG in memory only. Nothing is written to disk.
        buffer = io.BytesIO()
        pil_img.save(buffer, format="PNG", optimize=True)

        bits = len(buffer.getvalue()) * 8
        return (int(bits),)

class StringSizeBits:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {
                    "forceInput": True
                }),
            }
        }

    RETURN_TYPES = ("INT",)
    RETURN_NAMES = ("bits",)
    FUNCTION = "calculate"
    CATEGORY = "utils/size"

    def calculate(self, text):
        # UTF-8 encoded string size in bits
        bits = len(text.encode("utf-8")) * 8
        return (int(bits),)

NODE_CLASS_MAPPINGS = {
    "ImagePNGSizeBits": ImagePNGSizeBits,
    "StringSizeBits": StringSizeBits,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ImagePNGSizeBits": "Image PNG Size in Bits",
    "StringSizeBits": "String Size in Bits",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]