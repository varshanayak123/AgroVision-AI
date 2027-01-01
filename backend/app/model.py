
"""Loads the trained model (if present) and runs inference."""
import io
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"
IMG_SIZE = (224, 224)
MODEL_FILE = "model_resumed.keras"


def model_available() -> bool:
    return (
        (MODEL_DIR / MODEL_FILE).exists()
        and (MODEL_DIR / "labels.json").exists()
    )


@lru_cache(maxsize=1)
def load():
    import tensorflow as tf

    model = tf.keras.models.load_model(MODEL_DIR / MODEL_FILE)
    labels = json.loads((MODEL_DIR / "labels.json").read_text())

    return model, labels


def open_image(data: bytes) -> Image.Image:
    img = Image.open(io.BytesIO(data))

    if img.format not in ("JPEG", "PNG") or img.width * img.height > 25_000_000:
        raise ValueError("Unsupported image")

    return ImageOps.exif_transpose(img).convert("RGB")


def classify(img: Image.Image) -> tuple[str, float]:
    model, labels = load()

    batch = np.asarray(
        img.resize(IMG_SIZE),
        dtype="float32"
    )[None]

    probs = model.predict(batch, verbose=0)[0]
    best = int(np.argmax(probs))

    return labels[best], float(probs[best])
