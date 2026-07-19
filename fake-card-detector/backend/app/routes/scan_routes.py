from fastapi import APIRouter, UploadFile, File, Depends

from app.auth.dependencies import get_current_user
from app.models.user import UserModel
from app.models.scan import ScanModel
from app.database import scans_collection
from app.schemas.scan_schema import ScanResultOut
from app.utils.file_utils import save_upload, cleanup_file
from app.services.ela_service import generate_ela
from app.services.metadata_service import analyze_metadata
from app.services.ocr_service import extract_card_number
from app.services.cnn_service import predict_forgery_score
from app.services.verdict_service import build_verdict

router = APIRouter(prefix="/scan", tags=["scan"])


@router.post("/check", response_model=ScanResultOut)
async def check_card(file: UploadFile = File(...), current_user: UserModel = Depends(get_current_user)):
    saved_path = await save_upload(file)
    ela_path = None

    try:
        ela_path, ela_score = generate_ela(saved_path)
        metadata_flags = analyze_metadata(saved_path)
        ocr_text, ocr_digits = extract_card_number(saved_path)
        cnn_score = predict_forgery_score(ela_path)

        verdict = build_verdict(ela_score, metadata_flags, ocr_digits, cnn_score)

        scan = ScanModel(
            user_id=str(current_user.id),
            verdict=verdict["verdict"],
            confidence=verdict["confidence"],
            reasons=verdict["reasons"],
            ela_score=ela_score,
            metadata_flags=metadata_flags,
            ocr_text=ocr_text,
            original_filename=file.filename,
        )
        inserted = await scans_collection.insert_one(scan.to_doc())

        return ScanResultOut(
            id=str(inserted.inserted_id),
            verdict=verdict["verdict"],
            confidence=verdict["confidence"],
            reasons=verdict["reasons"],
            ela_score=ela_score,
            metadata_flags=metadata_flags,
            ocr_text=ocr_text,
            original_filename=file.filename,
            created_at=scan.created_at,
        )
    finally:
        cleanup_file(saved_path)
        if ela_path:
            cleanup_file(ela_path)
