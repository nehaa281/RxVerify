"""Prescription analysis API routes."""

from google.api_core import exceptions as gcp_exceptions
from google.auth.exceptions import DefaultCredentialsError
from fastapi import APIRouter, File, HTTPException, UploadFile

from services.ocr import extract_text_from_image

router = APIRouter(tags=["prescription"])

# Reasonable default for prescription photos (adjust if needed)
MAX_UPLOAD_BYTES = 10 * 1024 * 1024


@router.post("/analyze-prescription")
async def analyze_prescription(file: UploadFile = File(...)) -> dict[str, str]:
    """
    Accept an image upload and return OCR text as JSON.
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Expected an image file (Content-Type image/*).",
        )

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Empty file.")

    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum size is {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
        )

    try:
        text = extract_text_from_image(data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except DefaultCredentialsError as exc:
        raise HTTPException(
            status_code=503,
            detail="Google Cloud credentials not configured. Set GOOGLE_APPLICATION_CREDENTIALS "
            "or use gcloud auth application-default login.",
        ) from exc
    except gcp_exceptions.GoogleAPICallError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Vision API error: {exc.message or str(exc)}",
        ) from exc

    return {"text": text}
