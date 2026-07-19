from pydantic import BaseModel
from datetime import datetime


class ScanResultOut(BaseModel):
    id: str
    verdict: str
    confidence: float
    reasons: list[str]
    ela_score: float
    metadata_flags: list[str]
    ocr_text: str
    original_filename: str
    created_at: datetime
