"""Baixa as fotos listadas em assets/fotos/fontes.json (Unsplash, licença livre para uso comercial)
e salva em assets/fotos/<nome>.jpg com no máximo 1600 px. Roda no GitHub Actions."""
import io, json, pathlib, urllib.request
from PIL import Image

PASTA = pathlib.Path(__file__).resolve().parent.parent / "assets/fotos"
for nome, info in json.loads((PASTA / "fontes.json").read_text()).items():
    destino = PASTA / f"{nome}.jpg"
    if destino.exists():
        continue
    url = f"https://unsplash.com/photos/{info['unsplash_id']}/download?force=true"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        dados = urllib.request.urlopen(req, timeout=120).read()
        img = Image.open(io.BytesIO(dados)).convert("RGB")
        img.thumbnail((1600, 1600))
        img.save(destino, quality=86)
        print("ok", nome, img.size)
    except Exception as e:
        print("ERRO", nome, e)
