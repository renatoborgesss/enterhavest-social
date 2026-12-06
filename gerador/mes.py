import json, re, pathlib, sys
from datetime import date, timedelta
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from week1 import editorial, glow, info, b, INFO_X, HT
from render2 import BASE, R1, R3, R4, VE, VM, VC, PC
from conteudo_mes import POSTS
from playwright.sync_api import sync_playwright
from PIL import Image

ETAG = {"neg": "Negociação<br>no agro", "soft": "Soft skills<br>no agro", "prosp": "Prospecção<br>no agro", "carr": "Carreira<br>no agro",
        "emp": "Para<br>empresas", "eh": "Enter<br>Harvest", "hum": "Humor<br>no campo", "op": "Opinião", "dados": "Dados<br>do agro"}
GTAG = {"neg": "Negociação", "soft": "Soft skills", "prosp": "Prospecção", "carr": "Carreira", "emp": "Para empresas", "eh": "Enter Harvest", "op": "Opinião", "dados": "Dados", "hum": "Humor"}
NOME = {"neg": "Negociação", "soft": "Soft skills", "prosp": "Prospecção", "carr": "Carreira", "emp": "Para empresas", "eh": "Enter Harvest", "op": "Opinião", "dados": "Dados"}

def mk(t):
    t = re.sub(r"\*(.+?)\*", r"<span class=a>\1</span>", t)
    return re.sub(r"_(.+?)_", r"<span class=ring>\1</span>", t)

def build(pil, kind, data):
    if kind == "E":
        return "ed", editorial([(mk(t), l) for t, l in data], ETAG[pil], last_bl="Envie para um RTV." if pil == "hum" else "@enterharvest")
    if kind == "G":
        cover, sub, cards, cta = data
        return "glow", glow(mk(cover), sub, cards, mk(cta), GTAG[pil])
    title, sub, blocks, q, *extra = data
    cores = [VC, VM, VE, PC]
    body = '<div class="grid">' + "".join(b(i + 1, cores[i], t, s, "st j") for i, (t, s) in enumerate(blocks)) + "</div>"
    if extra:
        body += f'<div style="margin-top:20px">{b(5, "#E8B931", extra[0][0], extra[0][1], "st j ms")}</div>'
    return "info", [info(title, sub, body, q, f"Enter Harvest · {NOME[pil]} · @enterharvest")]

FIT = """() => { const e = document.querySelector('.big'); if (!e) return 0; let n = 0;
  const bad = () => { const r = document.createRange(); r.selectNodeContents(e); const b = r.getBoundingClientRect();
    return e.scrollWidth > e.clientWidth + 2 || b.right > 1040 || b.bottom > 1200; };
  while (bad() && n < 30) { e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) - 4) + 'px'; n++; } return n; }"""
def fit(pg):
    n = pg.evaluate(FIT)
    if n: print("ajuste", n)

X = INFO_X + ".j{min-height:250px}.j .bs{font-size:28px}"

def ordem():
    """Espalha os pilares ao longo do mês; Natal e Ano-novo em datas fixas."""
    fixos = {"natal", "ano-novo"}
    por = {}
    for p in POSTS:
        if p[1] not in fixos: por.setdefault(p[0], []).append(p)
    seq = []
    for pil, lst in por.items():
        for i, p in enumerate(lst): seq.append(((i + 0.5) / len(lst), list(por).index(pil), p))
    return [p for *_, p in sorted(seq, key=lambda x: (x[0], x[1]))], {p[1]: p for p in POSTS if p[1] in fixos}

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "mes"; out.mkdir(exist_ok=True)
    for f in out.glob("*"): f.unlink()
    rend = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for pil, slug, kind, data, cap in POSTS:
            k, slides = build(pil, kind, data); css = {"ed": R1, "glow": R3, "info": R4 + X}[k]; imgs = []
            for i, h in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{css}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(120); fit(pg)
                png = out / f"m-{slug}_{i:02d}.png"; pg.screenshot(path=str(png))
                jpg = png.with_suffix(".jpg"); Image.open(png).convert("RGB").save(jpg, quality=88); png.unlink(); imgs.append(jpg.name)
            rend[slug] = {"slug": f"m-{slug}", "pilar": NOME.get(pil, "Humor"), "images": imgs, "caption": cap + "\n\n" + HT}
        br.close()

    cal_atual = json.loads(pathlib.Path(__file__).resolve().parent.parent / "posts/calendario.json".read_text())
    feito = cal_atual[0]; pend = cal_atual[1:]
    seq, fixos = ordem()
    slots = [((date(2026, 12, 6) + timedelta(d)).isoformat(), h) for d in range(30) for h in ("09:00", "12:00", "18:00")]
    fila = pend + [rend[p[1]] for p in seq]
    cal = [feito]
    for d, h in slots:
        if (d, h) == ("2026-12-25", "12:00"): post = rend["natal"]
        elif (d, h) == ("2027-01-01", "12:00"): post = rend["ano-novo"]
        else: post = fila.pop(0)
        cal.append({**{k: v for k, v in post.items() if k not in ("date", "time")}, "date": d, "time": h})
    assert not fila, len(fila)
    (out / "calendario.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2))
    print(len(list(out.glob("*.jpg"))), "imagens;", len(cal), "posts;", cal[-1]["date"])
