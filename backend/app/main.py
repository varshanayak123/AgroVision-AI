import logging
import os
from typing import Literal
from uuid import UUID

from dotenv import load_dotenv
from fastapi import FastAPI, File, Header, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

from . import db, model
from .diseases import describe

load_dotenv()
MAX_BYTES = 5 * 1024 * 1024
app = FastAPI(title="AgroVision AI")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip().rstrip("/") for o in os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").split(",")],
    allow_methods=["GET", "POST"], allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"ok": True, "model_loaded": model.model_available(), "database": db.configured()}


@app.post("/predict")
def predict(file: UploadFile = File(...), lang: Literal["en", "hi", "mr"] = "en",
            crop: Literal["Tomato", "Potato", "Apple", "Grape", "Corn"] = Query(...),
            x_client_id: UUID = Header()):
    data = file.file.read(MAX_BYTES + 1)  # kept in memory only, never stored by us
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image must be 5 MB or smaller")
    try:
        img = model.open_image(data)
    except (OSError, ValueError, Image.DecompressionBombError):
        raise HTTPException(400, "Upload a valid JPG or PNG image")

    if not model.model_available():
        if os.getenv("DEMO_MODE", "true").lower() != "true":
            raise HTTPException(503, "Model is not available")
        return {**describe("Tomato___Early_blight", lang), "demo": True,
                "confidence": None, "low_confidence": False, "saved": False}

    try:
        label, score = model.classify(img, crop)
        info = describe(label, lang)
    except Exception:
        logging.exception("Inference failed")
        raise HTTPException(500, "Analysis failed")

    confidence = round(score * 100, 1)
    low = score < float(os.getenv("CONFIDENCE_THRESHOLD", "0.70"))
    if score < float(os.getenv("MIN_CONFIDENCE", "0.40")):
        # Too uncertain: send no disease or advice, and do not save it
        return {"crop_name": info["crop_name"], "unidentified": True, "demo": False,
                "confidence": None, "low_confidence": False, "saved": False}
    saved = False
    if db.configured():
        row = {k: info[k] for k in ("crop_name", "disease_name", "symptoms", "prevention_tips")}
        try:
            db.save({**row, "confidence": confidence, "client_id": str(x_client_id)})
            saved = True
        except Exception:
            logging.exception("Could not save scan")
    return {**info, "demo": False, "confidence": confidence, "low_confidence": low, "saved": saved}


@app.get("/history")
def history(x_client_id: UUID = Header()):
    if not db.configured():
        return []
    try:
        return db.recent(str(x_client_id))
    except Exception:
        logging.exception("Could not load history")
        raise HTTPException(502, "History is unavailable")
