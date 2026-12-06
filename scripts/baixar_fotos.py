"""Baixa as fotos listadas em assets/fotos/fontes.json pela API oficial do Unsplash
e salva em assets/fotos/<nome>.jpg (máx. 1600 px). Precisa do secret UNSPLASH_ACCESS_KEY
(chave gratuita em unsplash.com/developers). Roda no GitHub Actions."""
import io, json, os, pathlib, sys, urllib.request
from PIL import Image

CHAVE = os.getenv("UNSPLASH_ACCESS_KEY")
if not CHAVE:
    sys.exit("Falta o secret UNSPLASH_ACCESS_KEY (chave gratuita em unsplash.com/developers).")
API = "https://api.unsplash.com"
CAB = {"Authorization": f"Client-ID {CHAVE}", "Accept-Version": "v1"}
PASTA = pathlib.Path(__file__).resolve().parent.parent / "assets/fotos"

def get(url, cab=CAB):
    return urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=120).read()

LIMITE = 24  # chave "Demo" do Unsplash: 50 chamadas/hora, 2 por foto
feitas = 0
creditos = {}
for nome, info in json.loads((PASTA / "fontes.json").read_text()).items():
    destino = PASTA / f"{nome}.jpg"
    if destino.exists():
        continue
    if feitas >= LIMITE:
        print("Limite da hora atingido. Rode de novo em 1 hora para baixar o resto.")
        break
    feitas += 1
    try:
        foto = json.loads(get(f"{API}/photos/{info['unsplash_id']}"))
        get(foto["links"]["download_location"])  # registro de download exigido pelas regras da API
        dados = get(foto["urls"]["raw"] + "&w=1600&q=85&fm=jpg", {})
        img = Image.open(io.BytesIO(dados)).convert("RGB")
        img.thumbnail((1600, 1600))
        img.save(destino, quality=86)
        creditos[nome] = f"{foto['user']['name']} / Unsplash"
        print("ok", nome, img.size)
    except Exception as e:
        print("ERRO", nome, e)
if creditos:
    arq = PASTA / "creditos.json"
    antigo = json.loads(arq.read_text()) if arq.exists() else {}
    arq.write_text(json.dumps({**antigo, **creditos}, ensure_ascii=False, indent=1))
