import base64


def image_to_data_uri(filepath: str) -> str:
    """
    Converts an image file into a Base64 Data URI.
    """

    with open(filepath, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")

    return f"data:image/jpeg;base64,{encoded}"