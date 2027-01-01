import inspect, sys
from collections import Counter
from pathlib import Path
import tensorflow as tf

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "backend"))
from app import model as backend

net, labels = backend.load()
print(inspect.getsource(backend.load.__wrapped__))
print("Layers:", [l.name for l in net.layers])
crop = lambda label: label.split("___")[0]

def direct(path):  # same loading style as training
    img = tf.io.decode_image(tf.io.read_file(str(path)), channels=3, expand_animations=False)
    return net(tf.image.resize(img, (224, 224))[None], training=False).numpy()[0]

def via_backend(path):  # your API's code
    return backend.classify(backend.open_image(path.read_bytes()))[0]

total, ok_direct, ok_api, wrong = Counter(), Counter(), Counter(), Counter()
for folder in sorted((ROOT / "ml/data/test").iterdir()):
    for path in sorted(folder.iterdir())[:20]:
        c = crop(folder.name)
        a = crop(labels[int(direct(path).argmax())])
        b = crop(via_backend(path))
        total[c] += 1
        ok_direct[c] += a == c
        ok_api[c] += b == c
        if b != c:
            wrong[(c, b)] += 1

for c in total:
    print(f"{c}: direct {ok_direct[c]}/{total[c]}, backend {ok_api[c]}/{total[c]}")
print("Backend crop mistakes:", wrong.most_common(5))

if len(sys.argv) > 1:
    probs = direct(Path(sys.argv[1]))
    print("Your photo (direct):")
    for i in probs.argsort()[::-1][:5]:
        print(f"  {labels[i]}: {probs[i]:.1%}")
    print("Your photo (backend):", via_backend(Path(sys.argv[1])))