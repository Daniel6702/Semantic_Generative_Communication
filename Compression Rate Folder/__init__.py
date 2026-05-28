import torch
import io
from PIL import Image
import numpy as np

class ImageCompressionNode:
    def __init__(self):
        pass
        
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "compression_quality": ("INT", {"default": 80, "min": 1, "max": 100, "step": 1}),
                "format": (["JPEG", "WEBP"], {"default": "JPEG"}),
            },
        }
    
    RETURN_TYPES = ("IMAGE", "INT", "STRING")
    RETURN_NAMES = ("IMAGE", "FILE_SIZE_BITS", "SIZE_TEXT")
    FUNCTION = "compress_image"
    CATEGORY = "Image/Postprocessing"

    def compress_image(self, image, compression_quality, format):
        img_tensor = image[0]
        img_np = (img_tensor.cpu().numpy() * 255).astype(np.uint8)
        pil_img = Image.fromarray(img_np)

        buffer = io.BytesIO()
        pil_img.save(buffer, format=format, quality=compression_quality)

        file_size_bytes = buffer.tell()
        file_size_bits = file_size_bytes * 8

        buffer.seek(0)
        compressed_pil = Image.open(buffer)
        compressed_pil.load()

        compressed_np = np.array(compressed_pil).astype(np.float32) / 255.0
        compressed_tensor = torch.from_numpy(compressed_np).unsqueeze(0)

        size_text = f"{file_size_bits} bits"

        return (compressed_tensor, file_size_bits, size_text)

NODE_CLASS_MAPPINGS = {
    "ImageCompressionNode": ImageCompressionNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ImageCompressionNode": "Image Compression & Size"
}