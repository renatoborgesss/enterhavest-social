"""Recorta o assunto de uma foto (fundo transparente), para o modelo Recorte.
Requer: pip install onnxruntime numpy pillow
Uso: python3 scripts/recortar_foto.py foto.jpg saida.png [x1,y1,x2,y2] [escala]
O modelo ISNet (170 MB) é baixado uma vez para ~/.cache/enter-harvest/."""
import pathlib, sys, urllib.request
import numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx"
M = pathlib.Path.home() / ".cache/enter-harvest/isnet-general-use.onnx"
if len(sys.argv) < 3: sys.exit(__doc__)
if not M.exists():
    M.parent.mkdir(parents=True, exist_ok=True)
    parte = M.with_suffix(".parte"); urllib.request.urlretrieve(URL, parte); parte.rename(M)
im = Image.open(sys.argv[1]).convert("RGB")
if len(sys.argv) > 3: im = im.crop(tuple(int(v) for v in sys.argv[3].split(",")))
esc = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
s = ort.InferenceSession(str(M), providers=["CPUExecutionProvider"])
x = np.asarray(im.resize((1024, 1024), 3)).astype("float32") / 255 - .5
m = s.run(None, {s.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
m = np.clip(((m - m.min()) / (m.max() - m.min()) - .15) / .7, 0, 1)
a = Image.fromarray((m * 255).astype("uint8")).resize(im.size, 3)
im = im.resize((int(im.width * esc), int(im.height * esc)), 3)
im.putalpha(a.resize(im.size, 3).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)))
im = im.crop(im.getbbox()); im.save(sys.argv[2]); print(sys.argv[2], im.size)
