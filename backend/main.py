"""
RxVerify API — prescription image OCR.
"""

from pathlib import Path

from dotenv import load_dotenv

# Load backend/.env before any code that reads GOOGLE_APPLICATION_CREDENTIALS
load_dotenv(Path(__file__).resolve().parent / ".env")

from fastapi import FastAPI

from routers.prescription import router as prescription_router

app = FastAPI(
    title="RxVerify",
    description="API for prescription verification workflows.",
    version="0.1.0",
)

app.include_router(prescription_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
