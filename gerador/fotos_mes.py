"""Refaz a arte dos posts ainda não publicados com os estilos de foto (06/12/2026).
Mantém textos, slugs e nomes de arquivo; só troca o visual.
- Carrossel de texto (editorial): capa pôster com foto, miolo tipográfico numerado, fecho com foto.
- Carrossel de cards (verde com brilho): capa pôster com foto, cards numerados, fecho com foto.
- Infográfico: blocos sobre foto escurecida.
Saída: ./refeitos/<mesmos nomes>.jpg"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import render2
from render2 import BASE, R4, LN, SYM, blk, VE, VM, VC, PC
import estilos_foto as EF
import capas_rodizio as CRZ
import estilos_2027 as E27
from estilos_foto import foto, marca_foto, CIRC
import week1
from playwright.sync_api import sync_playwright
from PIL import Image

Y, K, CR = "#E8B931", "#0E1A12", "#F2F0E6"

POOL = {
    "Negociação": ["aperto-maos", "soja-lavoura", "homem-celular-campo", "aperto-maos-2", "caminhao-colheita"],
    "Soft skills": ["homem-celular-campo", "homem-drone", "soja-neblina", "dois-homens-campo", "gado-por-do-sol", "plantacao-por-do-sol"],
    "Prospecção": ["picape-terra", "trator-por-do-sol", "picape-poeira", "pulverizadores-aereo", "picape-verde", "colheitadeiras-duas"],
    "Carreira": ["homem-maquinas", "homem-drone", "tablet-curral", "drone-pulverizando", "trator-verde-amarelo", "celular-curral"],
    "Para empresas": ["silos-caminhoes", "maquina-preta", "colheitadeira-poeira", "silos-ceu", "trator-pulverizando-aereo", "silos-milho"],
    "Enter Harvest": ["campo-aereo-por-do-sol", "soja-lavoura", "pulverizadores-aereo", "trator-por-do-sol"],
    "Humor": ["gado-camera", "picape-poeira", "gado-campo", "trator-campo", "gado-pasto", "picape-terra"],
    "Opinião": ["aperto-maos", "homem-celular-campo", "dois-homens-campo", "celular-curral", "homem-maquinas", "picape-terra", "aperto-maos-2"],
    "Dados": ["planta-solo", "soja-neblina", "colheitadeiras-duas", "silos-milho"],
}
DISP = {p.stem for p in (ROOT / "assets/fotos").glob("*.jpg")}
POOL = {k: [f for f in v if f in DISP] or sorted(DISP) for k, v in POOL.items()}
_cont = {}
def prox(tema):
    lst = POOL.get(tema) or sorted(DISP)
    i = _cont.get(tema, 0); _cont[tema] = i + 1
    return lst[i % len(lst)]

CSS_X = """
.pt .a,.tx .a{color:#E8B931}.pt u,.tx u{text-decoration-color:#E8B931;text-decoration-thickness:10px;text-underline-offset:12px}
.ring{border:6px solid #E8B931;border-radius:50%;padding:0 26px;display:inline-block;transform:rotate(-3deg)}
.tx{position:absolute;left:70px;right:70px;top:300px;font:800 104px/1 U;letter-spacing:-3px;text-transform:uppercase;color:#F2F0E6}
.am .tx,.am .lb{color:#0E1A12}.am .tx .a{color:#1F2B22;text-decoration:underline;text-decoration-thickness:10px;text-underline-offset:10px}.am .ring{border-color:#1F2B22}
.lb{position:absolute;left:70px;right:70px;bottom:120px;font:500 36px/1.35 Inter;color:#F2F0E6}
.nb{position:absolute;top:70px;left:70px;font:500 120px U;letter-spacing:-4px;color:#6FAA5F}.am .nb{color:#1F2B22}
.pg{position:absolute;right:70px;top:96px;font:600 22px Inter;letter-spacing:2px;color:rgba(242,240,230,.6)}.am .pg{color:rgba(14,26,18,.6)}
.rod{position:absolute;left:70px;bottom:50px;font:600 20px Inter;color:rgba(242,240,230,.6)}.am .rod{color:rgba(14,26,18,.6)}
.fi{color:#F2F0E6}.fi .top{border-color:rgba(242,240,230,.5)}.fi .top span{color:#F2F0E6}.fi h1{color:#F2F0E6}.fi h1 i{color:#E8B931}
.fi .sub{color:rgba(242,240,230,.85)}.fi .q{color:#F2F0E6}.fi .q b{color:#E8B931}.fi .src{color:rgba(242,240,230,.7)}.fi .b{box-shadow:none;opacity:.95}
"""

def lim(t):  # remove marcação de quebra para pôster
    return t.replace("<br>", " ")

def texto(n, total, t, label, fundo, tag):
    cls = "am" if fundo == "am" else ""
    bg = Y if fundo == "am" else VE
    return (f'<div class="s {cls}" style="background:{bg};padding:0"><div class="nb">{n:02d}</div><div class="pg">{tag.upper()}</div>'
            f'<div class="tx fitp">{t}</div>{f"<div class=lb>{label}</div>" if label else ""}<div class="rod">@enterharvest · {n}/{total}</div></div>')

def capa(ft, t, sub, tag, fim=False):
    return (f'<div class="s" style="{foto(ft)};padding:0">{marca_foto(ft)}'
            f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,18,.25) 0%,rgba(14,26,18,.35) 35%,rgba(14,26,18,.93) 100%)"></div>'
            f'<img src="data:image/png;base64,{SYM}" style="position:absolute;top:60px;right:64px;width:64px">'
            f'<div style="position:absolute;top:66px;left:64px;font:700 22px Inter;letter-spacing:3px;color:{Y};text-transform:uppercase">{tag}</div>'
            f'<div class="pt fitp" style="left:64px;right:64px;bottom:{190 if sub else 130}px;font-size:{96 if fim else 112}px">{t}</div>'
            + (f'<div style="position:absolute;left:64px;right:64px;bottom:96px;font:500 32px/1.35 Inter;color:{CR}">{sub}</div>' if sub else "")
            + f'<div style="position:absolute;left:64px;bottom:44px;font:600 20px Inter;color:rgba(242,240,230,.75)">@enterharvest{" · arraste →" if not fim and sub is not None else ""}</div></div>')

def texto_simples(t):
    """HTML do conteúdo antigo para o texto dos estilos 2027: destaque vira *palavra*, o resto sai."""
    t = re.sub(r"<span class=(?:a|y|hl)>(.*?)</span>", r"*\1*", t or "")
    t = re.sub(r"<br\s*/?>", " ", t)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()

# Rodízio dos estilos 2027. Só vale para posts a partir de `inicio`; os já agendados mantêm o rodízio antigo.
# Fica desligado (ordem vazia) até a aprovação da nova ordem.
RODIZIO_2027 = {"inicio": ("2027-01-05", "09:00"), "ordem": []}


def estilo_do_post(i_antigo, i_novo, data_hora, kind):
    """Estilo de capa de um post. Antes de `inicio`: rodízio antigo de 6. Depois: a nova ordem, pulando o
    estilo que não serve para o tipo do post (infográfico só usa estilo de infográfico e vice-versa)."""
    ordem = RODIZIO_2027["ordem"]
    if not ordem or data_hora < RODIZIO_2027["inicio"]:
        return CRZ.ESTILOS[i_antigo % len(CRZ.ESTILOS)]
    for k in range(len(ordem)):
        e = ordem[(i_novo + k) % len(ordem)]
        e_info = e in E27.INFOGRAFICO or e in CRZ.ESTILOS
        e_car = e in E27.CARROSSEL or e in CRZ.ESTILOS
        if (kind == "info" and e_info) or (kind != "info" and e_car):
            return e
    return ordem[i_novo % len(ordem)]


class Ctx:
    tema = "Enter Harvest"
    estilo = "bilhete"

MAPA = {}

def editorial(slides, tag, last_bl="@enterharvest"):
    tg = re.sub("<br>", " ", tag); n = len(slides); out = []
    if Ctx.estilo in E27.CARROSSEL:
        fotos = [prox(Ctx.tema) for _ in range(n)]
        return E27.carrossel(Ctx.estilo, titulo=texto_simples(slides[0][0]), sub=texto_simples(slides[0][1]), tag=tg, fotos=fotos,
                             itens=[(texto_simples(t), texto_simples(bl)) for t, bl in slides[1:-1]], cta=texto_simples(slides[-1][0]))
    f1 = prox(Ctx.tema)
    for i, (t, bl) in enumerate(slides):
        bl = re.sub("<br>", " ", bl or "")
        if i == 0:
            out.append(CRZ.capa(Ctx.estilo, f1, lim(t), bl, tg))
        elif i == n - 1:
            out.append(capa(prox(Ctx.tema) if n > 2 else f1, lim(t), last_bl if last_bl != "@enterharvest" else "", tg, fim=True))
        else:
            out.append(texto(i + 1, n, t, bl, "am" if i % 3 == 2 else "ve", tg))
    return out

def glow(cover, sub, cards, cta, tag):
    n = len(cards) + 2
    if Ctx.estilo in E27.CARROSSEL:
        itens = []
        for head, ic, t, b in cards:
            if head.startswith(("“", '"')):
                head, t = t, head
            itens.append((texto_simples(t), texto_simples(b)))
        return E27.carrossel(Ctx.estilo, titulo=texto_simples(cover), sub=texto_simples(sub), tag=tag, itens=itens,
                             cta=texto_simples(cta), fotos=[prox(Ctx.tema) for _ in range(n)])
    out = [CRZ.capa(Ctx.estilo, prox(Ctx.tema), lim(cover), sub, tag)]
    for k, (head, ic, t, b) in enumerate(cards, 2):
        if head.startswith(("“", '"')):  # quiz: a frase é o título
            head, t = t, head
        out.append(texto(k, n, t, f"<b style='color:{Y if k % 3 != 1 else K}'>{head}</b><br>{b}", "am" if k % 3 == 1 else "ve", tag))
    out.append(capa(prox(Ctx.tema), cta, "", tag, fim=True))
    return out

def info_2027(title, sub, blocks, q, extra=()):
    """Infográfico com estilo 2027: os blocos viram as placas (até 5). Silos só com números (itens com valor)."""
    etapas = [(texto_simples(t), texto_simples(s)) for t, s in list(blocks) + list(extra)][:5]
    return E27.placas(titulo=texto_simples(title), sub=texto_simples(sub), etapas=etapas, ft=prox(Ctx.tema),
                      cta=texto_simples(q) if len(texto_simples(q)) < 40 else "Salve para consultar depois.")


def info(title, sub, body, q, src):
    return CRZ.infografico(Ctx.estilo, prox(Ctx.tema), title, sub, body, q, src)

FIT = """() => { let n = 0; for (const e of document.querySelectorAll('.fitp')) {
  const bad = () => { const r = e.getBoundingClientRect(); return r.top < 150 || r.bottom > 1240 || e.scrollWidth > e.clientWidth + 2; };
  while (bad() && n < 40) { e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) - 4) + 'px'; n++; } } return n; }"""

def posts_semana1():
    """Reconstrói os posts das semanas 1 e 1b com as funções novas."""
    ns = {"__name__": "w1", "__file__": str(HERE / "week1.py")}
    src = (HERE / "week1.py").read_text() if (HERE / "week1.py").exists() else ""
    exec(compile(src, "week1", "exec"), ns)
    ini = src.index("POSTS = ["); fim = src.index("\n]", ini) + 2
    ns.update(editorial=editorial, glow=glow, info=info)
    out = {}
    from notion_temas import TEMAS
    seg = src[ini:fim]
    # executa post a post para trocar o tema antes de cada um
    itens = re.split(r'\n (?=\("2026)', seg[len("POSTS = ["):-2])
    for it in itens:
        it = it.strip().rstrip(",")
        if not it:
            continue
        slug = re.search(r'"(\d\d-12_[^"]+)"', it).group(1)
        Ctx.tema = TEMAS.get(slug, "Enter Harvest"); Ctx.estilo = MAPA.get(slug, "bilhete")
        d, s, kind, slides, cap = eval(it, ns)
        out[s] = (kind, slides)
    return out

def posts_semana1b():
    src = (HERE / "week1b.py").read_text()
    ns = {"__name__": "w1b", "__file__": str(HERE / "week1b.py"), "editorial": editorial, "glow": glow, "info": info}
    src = src.replace("from week1 import editorial, glow, info, b, INFO_X, HT, POSTS as P1", "from week1 import b, INFO_X, HT")
    pre, resto = src.split("NEW = [", 1)
    exec(compile(pre, "w1b", "exec"), ns)
    corpo = resto.split("\n]\n", 1)[0]
    from notion_temas import TEMAS
    out = {}
    for it in re.split(r'\n (?=\("1\d-12_)', corpo):
        it = it.strip().rstrip(",")
        if not it:
            continue
        slug = re.search(r'"(1\d-12_[^"]+)"', it).group(1)
        Ctx.tema = TEMAS.get(slug, "Enter Harvest"); Ctx.estilo = MAPA.get(slug, "bilhete")
        s, kind, slides, cap = eval(it, ns)
        out[s] = (kind, slides)
    return out

def posts_mes():
    import mes, conteudo_mes
    mes.editorial, mes.glow, mes.info = editorial, glow, info
    out = {}
    for pil, slug, kind, data, cap in conteudo_mes.POSTS:
        Ctx.tema = mes.NOME.get(pil, "Humor"); Ctx.estilo = MAPA.get(f"m-{slug}", "bilhete")
        if kind == "I" and Ctx.estilo in E27.INFOGRAFICO:
            k, slides = "info", info_2027(*data[:4], extra=data[4:])
        else:
            k, slides = mes.build(pil, kind, data)
        out[f"m-{slug}"] = ({"ed": "ed", "glow": "glow", "info": "info"}[k], slides)
    return out

def posts_v2():
    import mes, conteudo_v2
    mes.editorial, mes.glow, mes.info = editorial, glow, info
    out = {}
    for pil, slug, kind, data, cap in conteudo_v2.POSTS:
        Ctx.tema = mes.NOME.get(pil, "Humor"); Ctx.estilo = MAPA.get(f"m2-{slug}", "bilhete")
        if kind == "I" and Ctx.estilo in E27.INFOGRAFICO:
            k, slides = "info", info_2027(*data[:4], extra=data[4:])
        else:
            k, slides = mes.build(pil, kind, data)
        out[f"m2-{slug}"] = (k, slides)
    return out

if __name__ == "__main__":
    cal = json.loads((ROOT / "posts/calendario.json").read_text())
    publicados = {json.loads(f.read_text())["slug"] for f in (ROOT / "publicados").glob("*.json")}
    # rodízio estável: conta a partir do 1º post da regra (06/12 9h), publicado ou não
    pend = sorted((p for p in cal if (p["date"], p.get("time", "18:00")) >= ("2026-12-06", "09:00")), key=lambda p: (p["date"], p.get("time", "18:00")))
    import conteudo_mes, conteudo_v2
    TIPO = {f"m-{x[1]}": x[2] for x in conteudo_mes.POSTS} | {f"m2-{x[1]}": x[2] for x in conteudo_v2.POSTS}
    i_novo = 0
    for i, p in enumerate(pend):
        quando = (p["date"], p.get("time", "18:00"))
        MAPA[p["slug"]] = estilo_do_post(i, i_novo, quando, "info" if TIPO.get(p["slug"]) == "I" else "car")
        if RODIZIO_2027["ordem"] and quando >= RODIZIO_2027["inicio"]:
            i_novo = (RODIZIO_2027["ordem"].index(MAPA[p["slug"]]) + 1) if MAPA[p["slug"]] in RODIZIO_2027["ordem"] else i_novo + 1
    (HERE / "rodizio.json").write_text(json.dumps(MAPA, ensure_ascii=False, indent=1))
    todos = {**posts_semana1(), **posts_semana1b(), **posts_mes(), **posts_v2()}
    dest = HERE / "refeitos"; dest.mkdir(exist_ok=True)
    for f in dest.glob("*"): f.unlink()
    css = BASE + EF.CSS + CRZ.CSS + R4 + week1.INFO_X + ".j{min-height:250px}.j .bs{font-size:28px}" + CSS_X
    feitos = 0
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for p in cal:
            if p["slug"] in publicados or p["slug"] not in todos:
                continue
            kind, slides = todos[p["slug"]]
            assert len(slides) == len(p["images"]), (p["slug"], len(slides), len(p["images"]))
            if MAPA.get(p["slug"]) in E27.ESTILOS:  # estilos 2027 têm fontes e ajuste de texto próprios
                rel = E27.renderizar(slides, dest, "_e27", jpg=True)
                for (arq, erros), nome in zip(sorted(rel.items()), p["images"]):
                    (dest / arq).with_suffix(".jpg").rename(dest / nome); (dest / arq).unlink()
                    if erros: print("AVISO", nome, erros)
                feitos += 1
                continue
            for h, nome in zip(slides, p["images"]):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{h}</body></html>")
                pg.wait_for_timeout(100); pg.evaluate(CRZ.SCALE); pg.evaluate(FIT); pg.evaluate(CRZ.FIT)
                png = dest / "t.png"; pg.screenshot(path=str(png))
                Image.open(png).convert("RGB").save(dest / nome, quality=88)
            feitos += 1
        br.close()
    (dest / "t.png").unlink(missing_ok=True)
    print(feitos, "posts refeitos;", len(list(dest.glob("*.jpg"))), "imagens")
