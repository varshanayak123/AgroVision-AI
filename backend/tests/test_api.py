import io
import uuid

from fastapi.testclient import TestClient
from PIL import Image

from app import model
from app.diseases import ADVICE, CLASSES
from app.main import app

client = TestClient(app)
headers = {"X-Client-Id": str(uuid.uuid4())}


def upload(data, lang="en"):
    return client.post(f"/predict?lang={lang}&crop=Tomato", headers=headers, files={"file": ("a.png", data, "image/png")})


def test_rejects_non_image():
    assert upload(b"hello").status_code == 400


def test_rejects_large_file():
    assert upload(b"0" * (5 * 1024 * 1024 + 1)).status_code == 413


def test_demo_is_labelled(monkeypatch):
    monkeypatch.setattr(model, "model_available", lambda: False)
    monkeypatch.setenv("DEMO_MODE", "true")
    buf = io.BytesIO()
    Image.new("RGB", (50, 50), "green").save(buf, "PNG")
    body = upload(buf.getvalue(), "mr").json()
    assert body["demo"] and body["confidence"] is None


def test_every_class_has_advice():
    assert len(CLASSES) == 25
    assert all(set(ADVICE[c[2]]) == {"en", "hi", "mr"} for c in CLASSES.values())


def test_prediction_stays_within_selected_crop(monkeypatch):
    import numpy as np

    labels = ["Grape___Black_rot", "Tomato___Early_blight"]

    class Fake:
        def predict(self, batch, verbose=0):
            return np.array([[0.7, 0.3]])

    monkeypatch.setattr(model, "load", lambda: (Fake(), labels))
    label, score = model.classify(Image.new("RGB", (10, 10)), "Tomato")
    assert label == "Tomato___Early_blight" and abs(score - 0.3) < 1e-6


def test_very_low_confidence_gives_no_diagnosis(monkeypatch):
    monkeypatch.setattr(model, "model_available", lambda: True)
    monkeypatch.setattr(model, "classify", lambda img, crop: ("Tomato___Early_blight", 0.02))
    buf = io.BytesIO()
    Image.new("RGB", (50, 50), "green").save(buf, "PNG")
    body = upload(buf.getvalue()).json()
    assert body["unidentified"] and "disease_name" not in body
