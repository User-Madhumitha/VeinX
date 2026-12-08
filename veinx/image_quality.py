"""Non-diagnostic image capture checks for the screening demo."""

from io import BytesIO

from PIL import Image, ImageFilter, ImageStat, UnidentifiedImageError


def inspect_image(image_bytes):
    """Return basic capture-quality indicators, not a medical assessment."""
    if len(image_bytes) > 15 * 1024 * 1024:
        raise ValueError("This demo accepts images up to 15 MB. Choose a smaller JPG or PNG.")

    try:
        with Image.open(BytesIO(image_bytes)) as source:
            width, height = source.size
            if width * height > 40_000_000:
                raise ValueError("This image is too large to process in the demo. Choose a smaller image.")
            image = source.convert("RGB")
            grayscale = image.convert("L")
            brightness = ImageStat.Stat(grayscale).mean[0]
            edge_activity = ImageStat.Stat(grayscale.filter(ImageFilter.FIND_EDGES)).mean[0]
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("This file could not be read as an image. Try another JPG or PNG.") from exc

    tips = []
    if min(width, height) < 480:
        tips.append("Use a higher-resolution image if available.")
    if brightness < 55:
        tips.append("The image looks quite dark; try brighter, even lighting.")
    elif brightness > 210:
        tips.append("The image looks very bright; reduce glare and use softer lighting.")
    if edge_activity < 8:
        tips.append("The image may be soft or out of focus; try a steady, focused capture.")

    return {
        "width": width,
        "height": height,
        "brightness": round(brightness),
        "edge_activity": round(edge_activity, 1),
        "tips": tips,
        "summary": "Capture tips available" if tips else "No basic capture issues detected",
    }
