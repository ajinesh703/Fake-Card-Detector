from PIL import Image

EDIT_SOFTWARE_HINTS = [
    "photoshop", "gimp", "snapseed", "picsart",
    "lightroom", "canva", "pixlr", "facetune",
]

SOFTWARE_TAG_ID = 305


def analyze_metadata(image_path: str) -> list[str]:
    flags = []
    try:
        img = Image.open(image_path)
        exif = img.getexif()

        if not exif:
            flags.append("image carries no exif metadata at all, common for screenshots or re-exported files")
            return flags

        software = exif.get(SOFTWARE_TAG_ID)
        if software:
            sw = str(software).lower()
            if any(hint in sw for hint in EDIT_SOFTWARE_HINTS):
                flags.append(f"exif software tag points to an editing tool: {software}")

    except Exception:
        flags.append("metadata could not be read, file may be stripped or corrupted")

    return flags
