from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from bson.errors import InvalidId

from app.auth.dependencies import get_current_user
from app.models.user import UserModel
from app.database import scans_collection
from app.schemas.scan_schema import ScanResultOut

router = APIRouter(prefix="/scan", tags=["history"])


def _doc_to_out(doc) -> ScanResultOut:
    return ScanResultOut(
        id=str(doc["_id"]),
        verdict=doc["verdict"],
        confidence=doc["confidence"],
        reasons=doc["reasons"],
        ela_score=doc["ela_score"],
        metadata_flags=doc["metadata_flags"],
        ocr_text=doc["ocr_text"],
        original_filename=doc["original_filename"],
        created_at=doc["created_at"],
    )


@router.get("/history", response_model=list[ScanResultOut])
async def get_history(current_user: UserModel = Depends(get_current_user)):
    cursor = scans_collection.find({"user_id": str(current_user.id)}).sort("created_at", -1)
    return [_doc_to_out(doc) async for doc in cursor]


@router.get("/history/{scan_id}", response_model=ScanResultOut)
async def get_single_scan(scan_id: str, current_user: UserModel = Depends(get_current_user)):
    try:
        oid = ObjectId(scan_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail="invalid scan id")

    doc = await scans_collection.find_one({"_id": oid, "user_id": str(current_user.id)})
    if not doc:
        raise HTTPException(status_code=404, detail="scan not found")

    return _doc_to_out(doc)
