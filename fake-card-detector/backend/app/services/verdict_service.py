from app.config import settings
from app.services.luhn_service import luhn_valid, detect_network


def build_verdict(ela_score: float, metadata_flags: list, ocr_digits, cnn_score=None):
    reasons = list(metadata_flags)
    metadata_score = min(len(metadata_flags) * 0.5, 1.0)

    if ela_score > 0.55:
        reasons.append(f"error level analysis flagged uneven compression noise (score {ela_score})")

    ocr_score = 0.0
    if ocr_digits is None:
        ocr_score = 0.4
        reasons.append("could not read a clean 13-19 digit number off the card")
    elif not luhn_valid(ocr_digits):
        ocr_score = 1.0
        reasons.append("the digits printed on the card fail the luhn checksum")
    else:
        network = detect_network(ocr_digits)
        reasons.append(f"digits pass the luhn checksum, format matches {network}")

    weighted = (
        ela_score * settings.WEIGHT_ELA
        + metadata_score * settings.WEIGHT_METADATA
        + ocr_score * settings.WEIGHT_OCR
    )
    weight_total = settings.WEIGHT_ELA + settings.WEIGHT_METADATA + settings.WEIGHT_OCR

    if cnn_score is not None:
        weighted += cnn_score * settings.WEIGHT_CNN
        weight_total += settings.WEIGHT_CNN
        reasons.append(f"cnn forgery model gave a score of {round(cnn_score, 2)}")

    final_score = weighted / weight_total if weight_total else 0.0
    confidence = round(final_score * 100, 1)

    if final_score < 0.35:
        verdict = "Likely Authentic"
    elif final_score < 0.65:
        verdict = "Suspicious"
    else:
        verdict = "Likely Forged"

    if not reasons:
        reasons.append("no red flags found across any of the checks")

    return {"verdict": verdict, "confidence": confidence, "reasons": reasons}
