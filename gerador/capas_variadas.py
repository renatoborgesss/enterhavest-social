"""Capas variadas (uma linguagem por post), a partir das referências de 05/12."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render2 import BASE, SYM, LN, LC
from estilos_foto import foto, marca_foto, CIRC
from week1 import UF

Y, K, VE, VM, VC, CR = "#E8B931", "#0E1A12", "#1F2B22", "#2F6B3A", "#6FAA5F", "#F2F0E6"
CSS = """
.u{font-family:U;font-weight:800;text-transform:uppercase;letter-spacing:-2px;line-height:.95}
.tag{font:700 22px Inter;letter-spacing:3px;text-transform:uppercase}
.tape{position:absolute;width:170px;height:46px;background:rgba(242,240,230,.6)}
.hl{background:#E8B931;color:#0E1A12;padding:2px 16px;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sw{position:absolute;bottom:44px;font:600 22px Inter}
"""
sym = lambda c="": f'<img src="data:image/png;base64,{SYM}" style="position:absolute;width:62px;{c}">'

# 1. Bilhete de papel sobre foto (ref. Alastro, último quadro)
def bilhete(ft, titulo, sub, tag):
    return f"""<div class="s" style="{foto(ft)}">{marca_foto(ft)}
<div style="position:absolute;inset:0;background:rgba(14,26,18,.45)"></div>
<div class="tag" style="position:absolute;top:64px;left:64px;color:{Y}">{tag}</div>{sym("top:56px;right:64px")}
<div style="position:absolute;left:150px;right:150px;top:300px;background:{CR};padding:70px 60px 60px;transform:rotate(-3deg);box-shadow:0 24px 50px rgba(0,0,0,.45)">
 <div class="tape" style="top:-24px;left:50%;margin-left:-85px;transform:rotate(4deg)"></div>
 <div class="u" style="font-size:86px;color:{VE}">{titulo}</div>
 <div style="font:500 32px/1.35 Inter;color:{VE};margin-top:34px;border-top:4px solid {Y};padding-top:24px">{sub}</div></div>
<div class="sw" style="left:64px;color:{CR}">@enterharvest · arraste →</div></div>"""

# 2. Faixa de foto + dados em barras (infográfico com foto)
def faixa_dados(ft, titulo, sub, dados, q, fonte):
    mx = max(v for _, v in dados)
    barras = "".join(f"""<div style="display:flex;align-items:center;gap:22px;margin:0 0 16px">
<div style="width:70px;font:800 34px U;color:{Y if i < 3 else CR}">{uf}</div>
<div style="flex:1;height:52px;background:rgba(242,240,230,.08);border-radius:10px;overflow:hidden">
<div style="height:100%;width:{v / mx * 100:.0f}%;background:{Y if i < 3 else VC};border-radius:10px"></div></div>
<div style="width:120px;text-align:right;font:700 30px Inter;color:{CR}">{v:,}</div></div>""".replace(",", ".") for i, (uf, v) in enumerate(dados))
    return f"""<div class="s" style="background:{VE}">
<div style="position:absolute;top:0;left:0;right:0;height:500px;{foto(ft)}">{marca_foto(ft)}</div>
<div style="position:absolute;top:0;left:0;right:0;height:500px;background:linear-gradient(180deg,rgba(14,26,18,.2),rgba(31,43,34,1))"></div>
<img src="data:image/png;base64,{LN}" style="position:absolute;top:56px;left:64px;height:44px">
<div style="position:absolute;top:250px;left:64px;right:64px;font:800 70px/1.12 U;color:{CR};letter-spacing:-2px"><span class="hl">{titulo[0]}</span> {titulo[1]}</div>
<div style="position:absolute;top:530px;left:64px;right:64px;font:500 28px Inter;color:rgba(242,240,230,.8)">{sub}</div>
<div style="position:absolute;top:600px;left:64px;right:64px">{barras}</div>
<div style="position:absolute;left:64px;right:64px;bottom:96px;font:600 30px/1.35 Inter;color:{CR}">{q}</div>
<div style="position:absolute;left:64px;bottom:44px;font:500 20px Inter;color:rgba(242,240,230,.6)">{fonte}</div></div>"""

# 3. Fundo amarelo, título no topo, foto presa com fita (ref. Mobile Video School)
def fita(ft, titulo, sub, tag):
    return f"""<div class="s" style="background:{Y}">
<div class="tag" style="position:absolute;top:64px;left:70px;color:{VE}">{tag}</div>
<img src="data:image/png;base64,{LC}" style="position:absolute;top:56px;right:70px;height:42px">
<div class="u" style="position:absolute;top:150px;left:70px;right:70px;font-size:92px;color:{K}">{titulo}</div>
<div style="position:absolute;left:120px;right:120px;top:640px;height:500px;{foto(ft)};border:14px solid {CR};transform:rotate(2.5deg);box-shadow:0 20px 40px rgba(0,0,0,.3)">{marca_foto(ft)}</div>
<div class="tape" style="top:615px;left:90px;transform:rotate(-14deg)"></div><div class="tape" style="top:1100px;right:80px;transform:rotate(-8deg)"></div>
<div style="position:absolute;left:70px;bottom:44px;font:700 30px Inter;color:{K};background:{CR};padding:10px 22px;border-radius:8px">{sub}</div>
<div class="sw" style="right:70px;color:{K}">arraste →</div></div>"""

# 4. Cinematográfico centralizado com destaque em caixa (ref. smart home)
def cinema(ft, antes, destaque, depois, sub, tag):
    return f"""<div class="s" style="{foto(ft)}">{marca_foto(ft)}
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(14,26,18,.35),rgba(14,26,18,.9) 75%)"></div>
<img src="data:image/png;base64,{LN}" style="position:absolute;top:60px;left:50%;transform:translateX(-50%);height:44px">
<div style="position:absolute;top:400px;left:90px;right:90px;text-align:center;font:500 78px/1.18 U;color:{CR};letter-spacing:-2px">{antes} <span class="hl">{destaque}</span> {depois}</div>
<div style="position:absolute;bottom:200px;left:0;right:0;text-align:center"><span class="tag" style="color:{Y};border:2px solid {Y};padding:12px 26px;border-radius:40px">{tag}</span></div>
<div style="position:absolute;bottom:120px;left:0;right:0;text-align:center;font:500 30px Inter;color:rgba(242,240,230,.85)">{sub}</div>
<div class="sw" style="left:0;right:0;text-align:center;color:rgba(242,240,230,.6)">@enterharvest · arraste →</div></div>"""

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    from PIL import Image
    capas = [
        ("1_bilhete_rtv", bilhete("homem-maquinas", "RTV não é só vendedor.", "Técnica. Relacionamento. Meta.", "Carreira no agro")),
        ("2_faixa_dados_uf", faixa_dados("colheitadeiras-duas", ("Onde o agro", "mais contrata no comercial"),
            "Admissões em funções comerciais do agro, 2025", UF, "Na sua cidade, está faltando gente no comercial? <span style='color:#E8B931'>Salve este post.</span>",
            "Fonte: Novo CAGED, 2025 (só CLT) · @enterharvest")),
        ("3_fita_quiz", fita("trator-verde-amarelo", "Objeção, pergunta, negociação ou rejeição?", "Teste: qual é qual?", "Negociação no agro")),
        ("4_cinema_postura", cinema("soja-neblina", "Quem se sente", "inferior", "ao cliente não negocia.", "Postura também vende.", "Soft skills")),
    ]
    out = HERE / "capas_variadas"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for n, h in capas:
            pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{CSS}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(200)
            pg.screenshot(path=str(out / f"{n}.png"))
        br.close()
    fs = sorted(out.glob("*.png")); W, H = 540, 675
    s = Image.new("RGB", (2 * W, 2 * H), "white")
    for i, f in enumerate(fs): s.paste(Image.open(f).resize((W, H)), ((i % 2) * W, (i // 2) * H))
    s.save(HERE / "capas_variadas_sheet.png")

# 5. Tela retrô: monitor de tubo com o título na tela (ref. Alastro, TV antiga)
def tela(ft, titulo, sub, tag):
    return f"""<div class="s" style="background:{VE}">
<div style="position:absolute;inset:0;{foto(ft)};opacity:.25"></div>
<div class="tag" style="position:absolute;top:64px;left:64px;color:{Y}">{tag}</div>{sym("top:56px;right:64px")}
<div style="position:absolute;left:110px;right:110px;top:230px;height:760px;background:#d9d2bc;border-radius:56px;box-shadow:0 30px 60px rgba(0,0,0,.5),inset 0 -14px 0 #bfb69c;padding:56px 56px 150px">
 <div style="position:relative;height:100%;border-radius:60px/46px;background:radial-gradient(ellipse at 50% 40%,#2c4a33,#0E1A12 80%);box-shadow:inset 0 0 60px rgba(0,0,0,.8);overflow:hidden;display:flex;align-items:center;justify-content:center;padding:50px">
  <div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 2px,transparent 2px 5px)"></div>
  <div class="u" style="position:relative;font-size:84px;color:{Y};text-align:center;text-shadow:0 0 24px rgba(232,185,49,.55)">{titulo}</div></div>
 <div style="position:absolute;bottom:48px;left:70px;display:flex;gap:18px"><span style="width:46px;height:46px;border-radius:50%;background:#a79d82"></span><span style="width:46px;height:46px;border-radius:50%;background:#a79d82"></span></div>
 <div style="position:absolute;bottom:56px;right:70px;width:200px;height:30px;background:repeating-linear-gradient(90deg,#a79d82 0 8px,transparent 8px 16px)"></div></div>
<div style="position:absolute;left:64px;right:64px;bottom:110px;text-align:center;font:600 36px Inter;color:{CR}">{sub}</div>
<div class="sw" style="left:0;right:0;text-align:center;color:rgba(242,240,230,.6)">@enterharvest · arraste →</div></div>"""

# 6. Celular: o post na tela de um celular com brilho dourado (ref. mockups de perfil)
def celular(ft, titulo, chamada, tag):
    return f"""<div class="s" style="{foto(ft)}">{marca_foto(ft)}
<div style="position:absolute;inset:0;background:rgba(14,26,18,.62)"></div>
<div class="u" style="position:absolute;top:70px;left:64px;right:64px;font-size:64px;color:{CR}">{chamada}</div>
<div style="position:absolute;left:250px;top:330px;width:580px;height:1060px;border-radius:70px;background:#0E1A12;border:4px solid rgba(232,185,49,.9);box-shadow:0 0 70px rgba(232,185,49,.45);transform:rotate(-5deg);padding:26px">
 <div style="width:150px;height:34px;border-radius:20px;background:#000;margin:0 auto 22px"></div>
 <div style="display:flex;align-items:center;gap:16px;margin-bottom:18px"><div style="width:70px;height:70px;border-radius:50%;background:{VE};border:3px solid {Y};display:flex;align-items:center;justify-content:center"><img src="data:image/png;base64,{SYM}" style="width:38px"></div><div style="font:700 26px Inter;color:{CR}">enterharvest</div></div>
 <div style="height:560px;border-radius:18px;{foto(ft)};position:relative;overflow:hidden"><div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 30%,rgba(14,26,18,.92))"></div>
  <div class="u" style="position:absolute;left:28px;right:28px;bottom:30px;font-size:46px;color:{CR}">{titulo}</div></div>
 <div style="display:flex;gap:26px;margin-top:22px;font:700 30px Inter;color:{CR}"><span>♡</span><span>💬</span><span>➤</span><span style="margin-left:auto;color:{Y}">🔖</span></div>
 <div style="font:600 24px Inter;color:{CR};margin-top:14px">{tag} · salve para a próxima visita</div></div></div>"""

def _extra():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    capas = [("5_tela_esta-caro", tela("caminhao-colheita", "“Está caro.” E agora?", "Negociação na prática", "Negociação no agro")),
             ("6_celular_cliente-ideal", celular("trator-por-do-sol", "Defina seu cliente ideal", "Antes de pegar a estrada…", "Prospecção"))]
    out = HERE / "capas_variadas"
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for n, h in capas:
            pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{CSS}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(200)
            pg.screenshot(path=str(out / f"{n}.png"))
        br.close()
    W, H = 540, 675; s = Image.new("RGB", (2 * W, H), "white")
    for i, n in enumerate(capas): s.paste(Image.open(out / f"{n[0]}.png").resize((W, H)), (i * W, 0))
    s.save(HERE / "capas_variadas_extra.png")
