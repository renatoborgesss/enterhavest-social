import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render2 import BASE, R1, R3, R4, LN, LC, SYM, ICON, VE, VM, VC, PC
from playwright.sync_api import sync_playwright
from PIL import Image

HT = "#agro #agronegocio #carreiranoagro #vendasnoagro #rtv #negociacao #softskills #enterharvest"

# ---------- editorial ----------
def ed(cls, big, i, n, tag, bl=""):
    L = len(big.replace("<span class=a>", "").replace("</span>", ""))
    size = 150 if L < 24 else 120 if L < 48 else 96 if L < 80 else 76
    br = "&rarr;" if i < n else ""
    return (f'<div class="s {cls}"><div class="tl">Enter Harvest</div><div class="tr">{tag}<br>{i:02d}/{n:02d}</div>'
            f'<div class="big" style="top:200px;font-size:{size}px">{big}</div><div class="bl">{bl}</div><div class="br">{br}</div></div>')
def editorial(slides, tag, last_bl="@enterharvest"):
    n = len(slides); cyc = ["cr", "ve", "cr", "vm"]
    return [ed("cr" if i == 0 else cyc[i % 4], t, i + 1, n, tag, bl=(last_bl if i == n - 1 else b)) for i, (t, b) in enumerate(slides)]

# ---------- verde com brilho ----------
def gl(inner, i, n, tag):
    return (f'<div class="s"><div class="hd"><img class="lg" src="data:image/png;base64,{LN}"><span class="pill">{tag}</span></div>{inner}'
            f'<div class="ft"><span>enterharvest.com.br</span><span>{i:02d}/{n:02d}</span></div></div>')
def gcard(ic, t, b):
    return (f'<div class="card"><div class="ic"><svg width=100 height=100 viewBox="0 0 100 100">{ICON[ic]}</svg></div>'
            f'<div class="ct">{t}</div><div class="cb">{b}</div></div>')
COIN = f'<div class="coin"><img src="data:image/png;base64,{SYM}"></div>'
def glow(cover, sub, cards, cta, tag):
    n = len(cards) + 2
    out = [gl(f'<h1>{cover}</h1>{COIN}<h1 style="font-size:46px;margin-top:56px">{sub}</h1>', 1, n, tag)]
    for k, (head, ic, t, b) in enumerate(cards, 2):
        out.append(gl(f'<h1 style="font-size:60px">{head}</h1>' + gcard(ic, t, b), k, n, tag))
    out.append(gl(f'<h1 style="margin-top:220px">{cta}</h1><h1 style="font-size:40px;margin-top:60px;color:#cfe3c6">@enterharvest</h1>', n, n, tag))
    return out

# ---------- infográfico em blocos ----------
INFO_X = """.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-bottom:20px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.b2 .bt{font-size:40px}.b2 .bs{font-size:30px;margin:6px 0 0}.b2{min-height:330px}.b3 .bt{font-size:34px}.b3 .bs{font-size:26px;margin:4px 0 0}.b3{min-height:300px}
.st{min-height:320px}.st .bs{font:600 31px/1.4 Inter;margin:16px 0 0}.ms{background:#E8B931 !important;color:#1F2B22 !important}"""
def info(title, sub, body, q, src):
    return (f'<div class="s"><div class="top"><img class="lg" src="data:image/png;base64,{LC}"><span>Enter Harvest</span></div>'
            f'<h1>{title}</h1><div class="sub">{sub}</div>{body}<div class="q">{q}</div><div class="src">{src}</div></div>')
def b(n, bg, t, s, cls=""):
    return f'<div class="b {cls}" style="background:{bg}"><div class="n">{n}</div><div class="bt">{t}</div><div class="bs">{s}</div></div>'

UF = [("SP", 2886), ("MG", 2427), ("PR", 2158), ("MT", 1712), ("RS", 1640), ("GO", 1145), ("MS", 628)]
uf_body = ('<div class="g3">' + "".join(b(i + 1, [VE, VM, VC][i], u, f"{v:,}".replace(",", ".") + " admissões", "b2") for i, (u, v) in enumerate(UF[:3])) + '</div><div class="g4">'
           + "".join(b(i + 4, [VM, VC, VE, ""][i], u, f"{v:,}".replace(",", "."), "b3" + (" ms" if u == "MS" else "")) for i, (u, v) in enumerate(UF[3:])) + "</div>")
passos = [("Derrubar o muro", "“Compreendo, seu Carlos.”"), ("Trazer para perto", "“É comum pensar assim. Ninguém quer pagar mais do que deve.”"),
          ("Isolar a objeção", "“Além do preço, tem mais alguma coisa que não está de acordo?”"), ("Apresentar a solução", "“Posso explicar por que o valor é esse? Aí decidimos juntos.”")]
passos_body = '<div class="grid">' + "".join(b(i + 1, [VC, VM, VE, PC][i], t, s, "st") for i, (t, s) in enumerate(passos)) + "</div>"

POSTS = [
 ("2026-12-07", "07-12_enter-harvest", "glow", glow("O agro precisa de gente no <span class=a>comercial</span>.", "A gente prepara essa gente.", [
    ("Quem somos", "leaf", "Enter Harvest", "Seleção, formação e colocação de profissionais no comercial do agro."),
    ("O problema", "mega", "Faltava a ponte", "Tem vaga no comercial do agro e tem gente querendo entrar."),
    ("A formação", "clip", "Na prática do campo", "Técnica de vendas, negociação e soft skills."),
    ("O modelo", "leaf", "Só paga quem contrata", "O participante não paga. A empresa só paga quando contrata.")],
    "Envie para quem quer entrar no <span class=a>agro</span>.", "Enter Harvest"),
  "O agro precisa de gente no comercial. A gente prepara essa gente, da seleção à contratação.\n\nEnvie para quem quer entrar no comercial do agro."),
 ("2026-12-08", "08-12_rtv", "ed", editorial([
    ("rtv não é só <u>vendedor.</u>", "Técnica.<br>Relacionamento.<br>Meta."),
    ("é quem leva <span class=a>solução técnica</span> ao produtor e vende junto.", ""),
    ("visita.<br>diagnostica.<br>recomenda.<br><span class=a>acompanha.</span>", "A safra inteira."),
    ("fala com produtor, revenda, consultor e a própria <span class=a>empresa.</span>", ""),
    ("técnica<br>+ relação<br>+ <span class=ring>meta.</span>", "Esse é o RTV."),
    ("envie para quem está escolhendo a <span class=a>carreira.</span>", "")], "Carreira<br>no agro"),
  "RTV não é só vendedor. É quem une técnica e relacionamento no campo.\n\nConhece alguém que combina com essa função? Envie este post."),
 ("2026-12-09", "09-12_infografico-uf", "info", [info("Onde o agro mais <i>contrata</i> no comercial", "Admissões em funções comerciais do agro, 2025",
    uf_body, "Na sua cidade, está faltando gente no comercial? <b>Salve este post.</b>", "Fonte: Novo CAGED, 2025 (só CLT) · @enterharvest")],
  "SP, MG e PR lideram as admissões no comercial do agro. MS fechou 2025 com 628.\n\nNa sua cidade, está faltando gente no comercial? Salve para consultar depois."),
 ("2026-12-10", "10-12_quiz-objecao", "glow", glow("Objeção, pergunta, negociação ou <span class=a>rejeição</span>?", "Teste: qual é qual?", [
    ("“Preciso pensar no assunto.”", "clip", "Objeção", "Ainda tem dúvida para esclarecer."),
    ("“No que seu produto é diferente?”", "mega", "Pergunta", "Ele quer entender o valor."),
    ("“Se fechar hoje, tira o frete?”", "leaf", "Negociação", "Ele já quer comprar."),
    ("“Me tira da sua rota de visita.”", "clip", "Rejeição", "Um não claro. Respeite e siga.")],
    "Só a rejeição é um <span class=a>não</span>. O resto é conversa. Salve.", "Negociação"),
  "Nem todo “não” é um não. Saber separar objeção, pergunta, negociação e rejeição muda a visita.\n\nSalve e treine antes da próxima visita."),
 ("2026-12-11", "11-12_postura", "ed", editorial([
    ("quem se sente <span class=a>inferior</span> ao cliente não negocia.", "Postura também vende."),
    ("passivo: aceita a primeira objeção e baixa o preço.", "Postura passiva"),
    ("ativo: pergunta, conhece o valor e propõe o <span class=a>próximo passo.</span>", "Postura ativa"),
    ("confiança vem de <span class=a>preparo.</span>", "Produto, cliente e safra."),
    ("você resolve um problema. não pede <span class=ring>favor.</span>", ""),
    ("salve para ler antes da próxima <span class=a>visita.</span>", "")], "Soft<br>skills"),
  "Postura também vende. Quem chega preparado conversa de igual para igual com o produtor.\n\nSalve para ler antes da próxima visita."),
 ("2026-12-12", "12-12_infografico-objecoes", "info", [info("4 passos para lidar com <i>objeções</i>", "Exemplo: o produtor diz “está caro”",
    passos_body, "Objeção não é o fim da visita. É o começo da negociação. <b>Salve.</b>", "Enter Harvest · Negociação no agro · @enterharvest")],
  "Objeção não é o fim da visita. É o começo da negociação.\n\nSalve e use na próxima visita."),
 ("2026-12-13", "13-12_humor-cha-de-cadeira", "ed", editorial([
    ("duas horas na varanda esperando o <span class=a>produtor.</span>", "Chá de cadeira."),
    ("é assim ou <span class=ring>não é?</span>", "")], "Humor<br>no campo", last_bl="Envie para um colega."),
  "Chá de cadeira faz parte da rotina de quem vende no agro.\n\nEnvie para um colega que já passou por isso."),
]

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "semana1"; out.mkdir(exist_ok=True)
    for f in out.glob("*"): f.unlink()
    cal = []
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for date, slug, kind, slides, cap in POSTS:
            css = {"ed": R1, "glow": R3, "info": R4 + INFO_X}[kind]
            imgs = []
            for i, h in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{css}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(150)
                png = out / f"{slug}_{i:02d}.png"; pg.screenshot(path=str(png))
                jpg = png.with_suffix(".jpg"); Image.open(png).convert("RGB").save(jpg, quality=92); png.unlink()
                imgs.append(jpg.name)
            cal.append({"date": date, "time": "18:00", "slug": slug, "images": imgs, "caption": cap + "\n\n" + HT})
        br.close()
    (out / "calendario.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2))
    print(len(list(out.glob("*.jpg"))))
