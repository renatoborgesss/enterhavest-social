"""Baixa as fotos listadas em assets/fotos/fontes.json (Unsplash, licença livre para uso comercial)
e salva em assets/fotos/<nome>.jpg com no máximo 1600 px. Roda no GitHub Actions."""
import io, json, pathlib, re, urllib.request
from PIL import Image

PASTA = pathlib.Path(__file__).resolve().parent.parent / "assets/fotos"
for nome, info in json.loads((PASTA / "fontes.json").read_text()).items():
    destino = PASTA / f"{nome}.jpg"
    if destino.exists():
        continue
    try:
        ua = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
        html = urllib.request.urlopen(urllib.request.Request(info["pagina"], headers=ua), timeout=60).read().decode("utf8", "ignore")
        m = re.search(r'property="og:image" content="(https://images\.unsplash\.com/photo-[^"?]+)', html) or \
            re.search(r'(https://images\.unsplash\.com/photo-[0-9a-f-]+)', html)
        if not m:
            raise ValueError("imagem não encontrada na página")
        url = m.group(1) + "?w=1600&q=85&fm=jpg"
        dados = urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=120).read()
        img = Image.open(io.BytesIO(dados)).convert("RGB")
        img.thumbnail((1600, 1600))
        img.save(destino, quality=86)
        print("ok", nome, img.size)
    except Exception as e:
        print("ERRO", nome, e)
