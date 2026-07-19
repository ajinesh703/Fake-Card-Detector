import os
from PIL import Image, ImageChops, ImageEnhance
import numpy as np


def generate_ela(image_path: str, quality: int = 90, scale: int = 15):
    """
    Resaves the image at a known jpeg quality and diffs it against the
    original. Genuine, untouched photos compress fairly evenly. Spliced or
    retouched regions were already compressed once before being pasted in,
    so they light up differently in the diff - that's the classic ELA trick.

    Returns (path_to_ela_image, suspicion_score 0-1)
    """
    original = Image.open(image_path).convert("RGB")

    tmp_path = image_path + ".resaved.jpg"
    original.save(tmp_path, "JPEG", quality=quality)
    resaved = Image.open(tmp_path)

    diff = ImageChops.difference(original, resaved)
    arr = np.asarray(diff).astype(np.float32)

    extrema = diff.getextrema()
    max_diff = max(ex[1] for ex in extrema) or 1
    brightness = scale * 255.0 / max_diff
    ela_visual = ImageEnhance.Brightness(diff).enhance(brightness)

    ela_path = image_path + ".ela.png"
    ela_visual.save(ela_path)

    os.remove(tmp_path)

    std_diff = arr.std()
    high_diff_ratio = float((arr > 25).mean())

    # both pieces matter: a uniformly noisy image isn't necessarily edited,
    # but a high ratio of sharply-different pixels in specific patches is
    score = min((std_diff / 45.0) * 0.5 + high_diff_ratio * 0.5, 1.0)

    return ela_path, round(score, 4)
