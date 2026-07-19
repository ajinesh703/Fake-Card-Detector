import os
import uuid
from fastapi import UploadFile, HTTPException

from app.config import settings

ALLOWED_EXT = {".jpg", ".jpeg", ".png", ".webp"}


def validate_image(file: UploadFile):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXT:
        raise HTTPException(status_code=400, detail="only jpg/png/webp images are accepted")


async def save_upload(file: UploadFile) -> str:
    validate_image(file)

    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    ext = os.path.splitext(file.filename)[1].lower()
    fname = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(settings.UPLOAD_DIR, fname)

    content = await file.read()
    size_mb = len(content) / (1024 * 1024)
    if size_mb > settings.MAX_UPLOAD_MB:
        raise HTTPException(status_code=400, detail=f"file too large, keep it under {settings.MAX_UPLOAD_MB}MB")

    with open(path, "wb") as f:
        f.write(content)

    return path


def cleanup_file(path: str):
    try:
        if os.path.exists(path):
            os.remove(path)
    except OSError:
        pass
