"""Gera a versão story (1080×1920) de cada post do calendário: a capa do post no centro,
fundo com a própria capa desfocada e o aviso "Novo post no feed". Saída: posts/story_<slug>.jpg"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
M = json.loads((ROOT / "marca.json").read_text()) if (ROOT / "marca.json").exists() else {}
HANDLE = "@" + M.get("handle", "enterharvest")
COR = M.get("cores", {}).get("destaque", "#E8B931")
ESC = M.get("cores", {}).get("profundo", "#0E1A12")
FONTE = HERE / "assets/fonts/unbounded-latin-800-normal.woff2"

def fonte(tam):
    for f in (FONTE, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(str(f), tam)
        except Exception:
            pass
    return ImageFont.load_default()

def story(capa):
    W, H = 1080, 1920
    im = Image.open(capa).convert("RGB")
    fundo = im.resize((int(H * im.width / im.height), H)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(40))
    fundo = Image.blend(fundo, Image.new("RGB", (W, H), ESC), 0.55)
    w = 900; h = int(im.height * w / im.width)
    card = im.resize((w, h))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), 36, fill=255)
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    x, y = (W - w) // 2, 330
    ImageDraw.Draw(sombra).rounded_rectangle((x - 6, y + 20, x + w + 6, y + h + 34), 40, fill=(0, 0, 0, 120))
    fundo.paste(sombra.filter(ImageFilter.GaussianBlur(20)), (0, 0), sombra.filter(ImageFilter.GaussianBlur(20)))
    fundo.paste(card, (x, y), mask)
    d = ImageDraw.Draw(fundo)
    f1 = fonte(40); txt = "NOVO POST NO FEED"
    tw = d.textlength(txt, font=f1); px, py = (W - tw) // 2, 220
    d.rounded_rectangle((px - 34, py - 18, px + tw + 34, py + 62), 40, fill=COR)
    d.text((px, py), txt, font=f1, fill=ESC)
    f2 = fonte(36); t2 = f"Veja completo no perfil {HANDLE}"
    d.text(((W - d.textlength(t2, font=f2)) // 2, y + h + 70), t2, font=f2, fill="#F2F0E6")
    return fundo

if __name__ == "__main__":
    cal = json.loads((ROOT / "posts/calendario.json").read_text())
    feitos = 0
    for p in cal:
        capa = ROOT / "posts" / p["images"][0]
        if capa.exists():
            story(capa).save(ROOT / "posts" / f"story_{p['slug']}.jpg", quality=88); feitos += 1
    print(feitos, "stories gerados")
