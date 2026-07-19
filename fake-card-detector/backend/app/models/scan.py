from datetime import datetime
from bson import ObjectId


class ScanModel:
    def __init__(
        self,
        user_id: str,
        verdict: str,
        confidence: float,
        reasons: list,
        ela_score: float,
        metadata_flags: list,
        ocr_text: str,
        original_filename: str,
        _id: ObjectId = None,
        created_at: datetime = None,
    ):
        self.id = _id
        self.user_id = user_id
        self.verdict = verdict
        self.confidence = confidence
        self.reasons = reasons
        self.ela_score = ela_score
        self.metadata_flags = metadata_flags
        self.ocr_text = ocr_text
        self.original_filename = original_filename
        self.created_at = created_at or datetime.utcnow()

    def to_doc(self) -> dict:
        return {
            "user_id": self.user_id,
            "verdict": self.verdict,
            "confidence": self.confidence,
            "reasons": self.reasons,
            "ela_score": self.ela_score,
            "metadata_flags": self.metadata_flags,
            "ocr_text": self.ocr_text,
            "original_filename": self.original_filename,
            "created_at": self.created_at,
        }
