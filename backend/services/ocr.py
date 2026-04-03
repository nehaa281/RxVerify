"""OCR using Google Cloud Vision API."""

from google.cloud import vision


def extract_text_from_image(data: bytes) -> str:
    """
    Extract text from raw image bytes using DOCUMENT_TEXT_DETECTION (suited to dense text).

    Configure auth via Application Default Credentials, e.g. set
    ``GOOGLE_APPLICATION_CREDENTIALS`` to a service account JSON key path.

    Raises:
        ValueError: If the Vision API reports an error for this request.
    """
    client = vision.ImageAnnotatorClient()
    image = vision.Image(content=data)
    response = client.document_text_detection(image=image)

    if response.error.code:
        raise ValueError(response.error.message or "Vision API returned an error")

    if response.full_text_annotation:
        return response.full_text_annotation.text.strip()
    return ""
