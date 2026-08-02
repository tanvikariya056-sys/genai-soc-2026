import base64


import base64
import io
from PIL import Image

def image_to_data_uri(filepath: str) -> str:
    """
    Converts an image file into a compressed Base64 Data URI to prevent Groq rate limits.
    """
    with Image.open(filepath) as img:
        # Convert to RGB if needed (e.g. RGBA pngs)
        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        
        # Downscale if image is larger than 800px on any side
        img.thumbnail((800, 800), Image.Resampling.LANCZOS)
        
        # Save to buffer with compression
        buffer = io.BytesIO()
        img.save(buffer, format="JPEG", quality=70)
        encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return f"data:image/jpeg;base64,{encoded}"