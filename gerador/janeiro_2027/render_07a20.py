"""Renderiza os 40 posts de 07 a 20/01/2027. Uso: python3 gerador/janeiro_2027/render_07a20.py [números]"""
import json, pathlib, re, sys
G = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(G))
import fotos_mes as FM
import estilos_2027 as E27
import capas_rodizio as CRZ
import mes, week1, stories
from render2 import BASE, R4, VE, VM, VC, PC
import estilos_foto as EF
from playwright.sync_api import sync_playwright
from PIL import Image
exec((G / "janeiro_2027/conteudo_07a20.py").read_text())
OUT = G / "janeiro_2027/saida_07a20"; OUT.mkdir(exist_ok=True)
so = sys.argv[1:]  # números a renderizar (vazio = todos)

def old_mk(t):
    return mes.mk(t)

def slides_de(p):
    n, slug, est, pil, tit, sub, itens, cta, *_ , op = p
    FM.Ctx.tema = pil
    itens = [(re.sub(r"^\d+\.\s+", "", t), x) for t, x in itens] if est not in ("placas", "bilhete_info") else itens
    capa_ft = op.get("capa")
    if est in E27.CARROSSEL:
        fotos = [FM.prox(pil) for _ in range(len(itens) + 2)]
        if capa_ft: fotos[0] = capa_ft
        kw = {k: v for k, v in op.items() if k in ("recorte", "destaque", "rotulo", "rotulos")}
        return "e27", E27.carrossel(est, titulo=tit, sub=sub, tag=pil, fotos=fotos, itens=itens, cta=cta, **kw)
    if est == "placas":
        return "e27", E27.placas(titulo=tit, sub=sub, etapas=itens, ft=capa_ft or FM.prox(pil), cta=cta)
    if est == "bilhete_info":
        cores = [VC, VM, VE, PC]
        body = '<div class="grid">' + "".join(week1.b(i + 1, cores[i], t, s, "st j") for i, (t, s) in enumerate(itens)) + "</div>"
        return "old", [CRZ.infografico("bilhete", FM.prox(pil), tit, sub, body, f"<b>{cta}</b>", f"Enter Harvest · {pil} · @enterharvest")]
    total = len(itens) + 2
    out = [CRZ.capa(est, FM.prox(pil), FM.lim(old_mk(tit)), sub, pil)]
    for i, (t, bl) in enumerate(itens, 1):
        out.append(FM.texto(i + 1, total, t, bl, "am" if i % 3 == 2 else "ve", pil))
    out.append(FM.capa(FM.prox(pil), old_mk(cta), "", pil, fim=True))
    return "old", out

APERTA = """() => { for (const e of document.querySelectorAll('.fit,.fitp')) { let n = 0;
  while (e.scrollHeight > e.clientHeight + 10 && parseFloat(getComputedStyle(e).fontSize) > 46 && n < 40) { e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) - 3) + 'px'; n++; } } }"""
css = BASE + EF.CSS + CRZ.CSS + R4 + week1.INFO_X + ".j{min-height:250px}.j .bs{font-size:28px}" + FM.CSS_X
res = {}
if True:
    for p in P:
        if so and str(p[0]) not in so: continue
        tipo, sl = slides_de(p); slug = p[1]
        for f in OUT.glob(f"{slug}_*"): f.unlink()
        avisos = []
        if tipo == "e27":
            rel = E27.renderizar(sl, OUT, slug, jpg=True)
            for arq, err in rel.items():
                (OUT / arq).unlink()
                if err: avisos.append((arq, err))
        else:
          with sync_playwright() as pw:
            br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
            for i, h in enumerate(sl, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{h}</body></html>")
                pg.wait_for_timeout(150); pg.evaluate(CRZ.SCALE); pg.evaluate(FM.FIT); pg.evaluate(CRZ.FIT); pg.evaluate(APERTA)
                png = OUT / "t.png"; pg.screenshot(path=str(png))
                Image.open(png).convert("RGB").save(OUT / f"{slug}_{i:02d}.jpg", quality=88)
            (OUT / "t.png").unlink(missing_ok=True); br.close()
        stories.story(OUT / f"{slug}_01.jpg").save(OUT / f"story_{slug}.jpg", quality=88) if hasattr(stories, "story") else None
        res[p[0]] = (slug, len(sl), avisos)
        print(p[0], slug, len(sl), avisos or "ok", flush=True)
