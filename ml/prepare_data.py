"""Split the PlantVillage 'color' folder into train/val/test for our 5 crops."""
import argparse
import random
import shutil
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "backend"))
from app.diseases import CLASSES  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--source", type=Path, required=True)
parser.add_argument("--out", type=Path, default=Path(__file__).parent / "data")
args = parser.parse_args()

missing = [c for c in CLASSES if not (args.source / c).is_dir()]
if missing:
    sys.exit(f"Missing class folders in {args.source}: {missing}")
if args.out.exists():
    sys.exit(f"{args.out} already exists. Delete it first.")

random.seed(42)
for label in CLASSES:
    files = sorted(p for p in (args.source / label).iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
    random.shuffle(files)
    a, b = int(len(files) * 0.8), int(len(files) * 0.9)
    for split, group in (("train", files[:a]), ("val", files[a:b]), ("test", files[b:])):
        target = args.out / split / label
        target.mkdir(parents=True)
        for f in group:
            shutil.copy2(f, target / f.name)
    print(f"{label}: {len(files)}")
