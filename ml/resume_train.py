import json
from pathlib import Path
import tensorflow as tf

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "backend" / "models"

# Load existing checkpoint
model = tf.keras.models.load_model(OUT / "model.keras")

# Load dataset with smaller batch size
def load(split, shuffle):
    return tf.keras.utils.image_dataset_from_directory(
        ROOT / "data" / split,
        image_size=(224, 224),
        batch_size=8,
        shuffle=shuffle,
        seed=42
    )

train = load("train", True)
val = load("val", False)

# Save class names
names = train.class_names

# Compile with a lower learning rate
model.compile(
    optimizer=tf.keras.optimizers.Adam(1e-4),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Save separately to protect the original model
checkpoint = tf.keras.callbacks.ModelCheckpoint(
    OUT / "model_resumed.keras",
    save_best_only=True
)

# Continue training for one epoch
model.fit(
    train,
    validation_data=val,
    epochs=1,
    callbacks=[checkpoint]
)

(OUT / "labels.json").write_text(json.dumps(names, indent=2))

print("Resume training completed!")