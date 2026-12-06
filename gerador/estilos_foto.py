"""Estilos com foto (referências de 05/12): pôster, grade numerada, cinematográfico e perfil no celular.
Fotos em assets/fotos/<nome>.jpg. Sem a foto, mostra um marcador "FOTO: <nome>"."""
import base64, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from render2 import BASE, SYM, LN, VE, VM, VC, AM, CR, PC

FOTOS = pathlib.Path(__file__).resolve().parent.parent / "assets/fotos"
Y, K = "#E8B931", "#0E1A12"

def foto(nome, pos="center"):
    f = FOTOS / f"{nome}.jpg"
    if f.exists():
        return f"background:url(data:image/jpeg;base64,{base64.b64encode(f.read_bytes()).decode()}) {pos}/cover"
    return (f"background:repeating-linear-gradient(135deg,#24342a 0 28px,#1c2a21 28px 56px)")

def marca_foto(nome):
    return "" if (FOTOS / f"{nome}.jpg").exists() else \
        f'<div style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font:700 22px Inter;color:#6FAA5F;letter-spacing:2px;opacity:.8">FOTO: {nome.upper()}</div>'

CSS = """
.pt{position:absolute;font-family:U;font-weight:800;text-transform:uppercase;letter-spacing:-2px;line-height:.92;color:#F2F0E6}
.y{color:#E8B931}.sym{position:absolute;width:64px}
.tape{position:absolute;width:150px;height:42px;background:rgba(242,240,230,.55);transform:rotate(-8deg)}
.circ{position:relative;display:inline-block}.circ svg{position:absolute;left:-9%;top:-32%;width:118%;height:150%;overflow:visible}
.hl{background:#E8B931;color:#0E1A12;padding:0 14px;border-radius:6px}
.ic{display:flex;flex-direction:column;align-items:center;gap:12px;font:600 22px Inter;color:#F2F0E6;width:150px;text-align:center}
.ic span{width:76px;height:76px;border:2px solid #6FAA5F;border-radius:50%;display:flex;align-items:center;justify-content:center;font:800 30px U;color:#E8B931}
"""

CIRC = '<svg viewBox="0 0 100 40" preserveAspectRatio="none"><path d="M6 22C4 8 40 2 70 5C96 8 99 30 70 35C40 39 5 36 8 18" fill="none" stroke="var(--cc,#E8B931)" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'

def mk(t):
    import re
    t = re.sub(r"\*(.+?)\*", r'<span class="y">\1</span>', t)
    return re.sub(r"_(.+?)_", r'<span class="circ">\1' + CIRC + "</span>", t)

# 1. Pôster: foto em tela cheia, título gigante em caixa alta
def poster(nome_foto, titulo, sub="", tag="", tam=118):
    return f"""<div class="s" style="{foto(nome_foto)}">{marca_foto(nome_foto)}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,18,.15) 0%,rgba(14,26,18,.35) 40%,rgba(14,26,18,.92) 100%)"></div>
<img class="sym" src="data:image/png;base64,{SYM}" style="top:60px;right:64px">
{f'<div style="position:absolute;top:66px;left:64px;font:700 22px Inter;letter-spacing:3px;color:{Y};text-transform:uppercase">{tag}</div>' if tag else ''}
<div class="pt" style="left:64px;right:64px;bottom:{170 if sub else 120}px;font-size:{tam}px">{mk(titulo)}</div>
{f'<div style="position:absolute;left:64px;right:64px;bottom:90px;font:500 32px/1.35 Inter;color:#F2F0E6">{sub}</div>' if sub else ''}
<div style="position:absolute;left:64px;bottom:44px;font:600 20px Inter;color:rgba(242,240,230,.7)">@enterharvest</div></div>"""

# 2. Grade numerada: número, título, foto com fita adesiva
def grade(n, titulo, texto, nome_foto, fundo="escuro", rodape="@enterharvest"):
    bg, cor, cor2 = (VE, "#F2F0E6", VC) if fundo == "escuro" else (Y, K, VE)
    return f"""<div class="s" style="background:{bg};--cc:{'#E8B931' if fundo == 'escuro' else '#1F2B22'}">
<div style="position:absolute;top:70px;left:70px;font:500 120px U;color:{cor2};letter-spacing:-4px">{n:02d}</div>
<div class="pt" style="top:220px;left:70px;right:70px;font-size:96px;color:{cor}">{mk(titulo)}</div>
<div style="position:absolute;left:150px;right:110px;bottom:200px;height:500px;{foto(nome_foto)};transform:rotate(-2.5deg);border:14px solid #F2F0E6;box-shadow:0 18px 40px rgba(0,0,0,.35)">{marca_foto(nome_foto)}</div>
<div class="tape" style="left:120px;bottom:650px"></div><div class="tape" style="right:90px;bottom:200px;transform:rotate(12deg)"></div>
<div style="position:absolute;left:70px;right:70px;bottom:90px;font:500 34px/1.3 Inter;color:{cor}">{texto}</div>
<div style="position:absolute;left:70px;bottom:36px;font:600 20px Inter;color:{cor};opacity:.6">{rodape}</div></div>"""

# 3. Cinematográfico: foto escura, texto centralizado, destaque em caixa amarela, ícones
def cinema(nome_foto, titulo, destaque, texto, icones=(), rodape="enterharvest.com.br"):
    ics = "".join(f'<div class="ic"><span>{i+1}</span>{t}</div>' for i, t in enumerate(icones))
    return f"""<div class="s" style="{foto(nome_foto)}">{marca_foto(nome_foto)}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,18,.88) 0%,rgba(14,26,18,.55) 45%,rgba(14,26,18,.9) 100%)"></div>
<img src="data:image/png;base64,{LN}" style="position:absolute;top:60px;left:64px;height:46px">
<div style="position:absolute;top:220px;left:80px;right:80px;text-align:center;font:500 76px/1.12 U;color:#F2F0E6;letter-spacing:-2px">{titulo}<br><span class="hl">{destaque}</span></div>
<div style="position:absolute;top:500px;left:140px;right:140px;text-align:center;font:400 32px/1.4 Inter;color:rgba(242,240,230,.85)">{texto}</div>
<div style="position:absolute;bottom:250px;left:0;right:0;display:flex;justify-content:center;gap:40px">{ics}</div>
<div style="position:absolute;bottom:80px;left:0;right:0;text-align:center;font:800 54px U;color:#F2F0E6;letter-spacing:-1px">{rodape}</div></div>"""

# 4. Perfil no celular: mockup do @enterharvest com posts reais
def perfil(thumbs, nome_foto="soja-lavoura", chamada="Conteúdo prático para quem vende no agro.", cta="Siga @enterharvest"):
    grid = "".join(f'<div style="aspect-ratio:4/5;background:url(data:image/jpeg;base64,{t}) center/cover"></div>' for t in thumbs[:9])
    return f"""<div class="s" style="{foto(nome_foto)}">{marca_foto(nome_foto)}
<div style="position:absolute;inset:0;background:rgba(14,26,18,.55)"></div>
<div style="position:absolute;top:60px;left:0;right:0;text-align:center;font:800 64px/1 U;color:#F2F0E6;letter-spacing:-2px;text-transform:uppercase">{mk(cta)}</div>
<div style="position:absolute;top:180px;left:225px;width:630px;height:1100px;border-radius:64px;background:rgba(14,26,18,.72);border:3px solid rgba(232,185,49,.85);box-shadow:0 0 60px rgba(232,185,49,.35);padding:56px 34px;overflow:hidden">
 <div style="display:flex;align-items:center;gap:26px">
  <div style="width:130px;height:130px;border-radius:50%;background:{VE};border:4px solid {Y};display:flex;align-items:center;justify-content:center"><img src="data:image/png;base64,{SYM}" style="width:70px"></div>
  <div><div style="font:700 34px Inter;color:#F2F0E6">enterharvest</div><div style="font:400 24px Inter;color:rgba(242,240,230,.75);margin-top:6px">Enter Harvest</div></div></div>
 <div style="font:400 24px/1.4 Inter;color:#F2F0E6;margin:26px 0">{chamada}<br><span style="color:{VC}">enterharvest.com.br</span></div>
 <div style="display:flex;gap:14px;margin-bottom:26px"><div style="flex:1;background:{Y};color:{K};font:700 24px Inter;text-align:center;padding:16px;border-radius:14px">Seguir</div><div style="flex:1;border:2px solid rgba(242,240,230,.5);color:#F2F0E6;font:600 24px Inter;text-align:center;padding:14px;border-radius:14px">Mensagem</div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4px">{grid}</div></div></div>"""
