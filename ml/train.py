"""Train a MobileNetV2 CNN with transfer learning."""
import argparse
import json
from pathlib import Path

import tensorflow as tf
from tensorflow.keras import layers

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "backend" / "models"
parser = argparse.ArgumentParser()
parser.add_argument("--epochs", type=int, default=8)
parser.add_argument("--fine-tune", type=int, default=4)
args = parser.parse_args()


def load(split, shuffle):
    return tf.keras.utils.image_dataset_from_directory(
        ROOT / "data" / split, image_size=(224, 224), batch_size=32, shuffle=shuffle, seed=42)


train, val, test = load("train", True), load("val", False), load("test", False)
names = train.class_names

base = tf.keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")
base.trainable = False
inputs = layers.Input((224, 224, 3))
x = layers.RandomFlip("horizontal")(inputs)
x = layers.RandomRotation(0.1)(x)
x = layers.RandomZoom(0.1)(x)
x = layers.RandomContrast(0.2)(x)
x = layers.Rescaling(1 / 127.5, offset=-1)(x)
x = base(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.3)(x)
model = tf.keras.Model(inputs, layers.Dense(len(names), activation="softmax")(x))

OUT.mkdir(exist_ok=True)
callbacks = [tf.keras.callbacks.ModelCheckpoint(OUT / "model.keras", save_best_only=True)]


def fit(rate, epochs, initial=0):
    model.compile(tf.keras.optimizers.Adam(rate), "sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(train, validation_data=val, epochs=epochs, initial_epoch=initial, callbacks=callbacks)


fit(1e-3, args.epochs)
if args.fine_tune:
    base.trainable = True
    for layer in base.layers[:-30]:
        layer.trainable = False
    fit(1e-5, args.epochs + args.fine_tune, args.epochs)

(OUT / "labels.json").write_text(json.dumps(names, indent=2))
best = tf.keras.models.load_model(OUT / "model.keras")
print("Test loss, accuracy:", best.evaluate(test))
