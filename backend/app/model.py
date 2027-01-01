"""Loads the trained model (if present) and runs inference."""
import io
import json
import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"
IMG_SIZE = (224, 224)


def model_path() -> Path:
    name = os.getenv("MODEL_FILE")
    if name:
        return MODEL_DIR / name
    resumed = MODEL_DIR / "model_resumed.keras"
    return resumed if resumed.exists() else MODEL_DIR / "model.keras"


def model_available() -> bool:
    return model_path().exists() and (MODEL_DIR / "labels.json").exists()


@lru_cache(maxsize=1)
def load():
    import tensorflow as tf  # imported lazily so demo mode starts without it
    model = tf.keras.models.load_model(model_path())
    labels = json.loads((MODEL_DIR / "labels.json").read_text())
    return model, labels


def open_image(data: bytes) -> Image.Image:
    img = Image.open(io.BytesIO(data))
    if img.format not in ("JPEG", "PNG") or img.width * img.height > 25_000_000:
        raise ValueError("Unsupported image")
    return ImageOps.exif_transpose(img).convert("RGB")


def classify(img: Image.Image, crop: str) -> tuple[str, float]:
    """Return the best class of the selected crop, with its unadjusted probability."""
    model, labels = load()
    batch = np.asarray(img.resize(IMG_SIZE), dtype="float32")[None]
    probs = model.predict(batch, verbose=0)[0]
    # "Corn" matches the folder name "Corn_(maize)___..."
    allowed = [i for i, label in enumerate(labels) if label.startswith(crop)]
    best = max(allowed, key=lambda i: probs[i])
    return labels[best], float(probs[best])
