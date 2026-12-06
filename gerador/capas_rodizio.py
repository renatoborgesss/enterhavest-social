"""Regra de capas (06/12/2026): todo post usa um estilo diferente, em rodízio fixo de 6.
1 Bilhete · 2 Faixa de dados · 3 Fita amarela · 4 Cinema · 5 Tela retrô · 6 Celular → volta ao 1.
Vale para carrosséis (capa) e infográficos (imagem única com os dados dentro do estilo)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render2 import SYM, LN, LC
from estilos_foto import foto, marca_foto

ESTILOS = ["bilhete", "faixa", "fita", "cinema", "tela", "celular"]
Y, K, VE, VM, VC, CR = "#E8B931", "#0E1A12", "#1F2B22", "#2F6B3A", "#6FAA5F", "#F2F0E6"

CSS = """
.u{font-family:U;font-weight:800;text-transform:uppercase;letter-spacing:-2px;line-height:.95}
.tg{font:700 22px Inter;letter-spacing:3px;text-transform:uppercase}
.tape{position:absolute;width:170px;height:46px;background:rgba(242,240,230,.6)}
.hl,.cin .a,.fx .a{background:#E8B931;color:#0E1A12;padding:2px 14px;border-radius:6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.bil .a{color:#2F6B3A}.fit3 .a{text-decoration:underline;text-decoration-thickness:10px;text-underline-offset:10px}
.tel .a{color:#F2F0E6}.cel .a{color:#E8B931}
.ring{border:6px solid currentColor;border-radius:50%;padding:0 22px;display:inline-block;transform:rotate(-3deg)}
.sw{position:absolute;bottom:44px;font:600 22px Inter}
.box{position:absolute;overflow:hidden}.sc{width:968px;transform-origin:top left;position:absolute;left:0;top:0}
.inf .top{margin-bottom:0}
"""

SCALE = """() => { for (const b of document.querySelectorAll('.box')) { const c = b.querySelector('.sc'); if (!c) continue;
  const s = Math.min(b.clientWidth / c.scrollWidth, b.clientHeight / c.scrollHeight, 1);
  c.style.transform = `scale(${s})`; c.style.left = ((b.clientWidth - c.scrollWidth * s) / 2) + 'px'; c.style.top = ((b.clientHeight - c.scrollHeight * s) / 2) + 'px'; } }"""

FIT = """() => { let n = 0; for (const e of document.querySelectorAll('.fit')) {
  const lim = e.dataset.lim ? JSON.parse(e.dataset.lim) : null;
  const bad = () => { const r = e.getBoundingClientRect(); const p = e.parentElement.getBoundingClientRect();
    const hasH = e.style.height || e.style.maxHeight || e.style.inset;
    return e.scrollWidth > e.clientWidth + 2 || (hasH && e.scrollHeight > e.clientHeight * 1.12 + 4) || (lim && (r.top < lim[0] || r.bottom > lim[1])); };
  while (bad() && n < 60) { e.style.fontSize = (parseFloat(getComputedStyle(e).fontSize) - 3) + 'px'; n++; } } return n; }"""

sym = lambda c: f'<img src="data:image/png;base64,{SYM}" style="position:absolute;width:62px;{c}">'
fundo = lambda ft, extra="": f'<div style="position:absolute;inset:0;{foto(ft)}{extra}">{marca_foto(ft)}</div>'


def inf(title, sub, body, q, src, escuro):
    logo = LN if escuro else LC
    return (f'<div class="sc inf {"fi" if escuro else ""}"><div class="top"><img class="lg" src="data:image/png;base64,{logo}"><span>Enter Harvest</span></div>'
            f'<h1>{title}</h1><div class="sub">{sub}</div>{body}<div class="q">{q}</div><div class="src">{src}</div></div>')


# ---------------- 1. Bilhete ----------------
def bilhete(ft, titulo, sub, tag, data=None):
    if data:
        return (f'<div class="s bil" style="background:{VE}">{fundo(ft)}<div style="position:absolute;inset:0;background:rgba(14,26,18,.5)"></div>'
                f'<div style="position:absolute;left:50px;right:50px;top:70px;bottom:70px;background:{CR};transform:rotate(-1.2deg);box-shadow:0 24px 50px rgba(0,0,0,.45)">'
                f'<div class="tape" style="top:-22px;left:50%;margin-left:-85px;transform:rotate(3deg)"></div>'
                f'<div class="box" style="inset:40px 36px">{inf(*data, False)}</div></div></div>')
    return (f'<div class="s bil">{fundo(ft)}<div style="position:absolute;inset:0;background:rgba(14,26,18,.45)"></div>'
            f'<div class="tg" style="position:absolute;top:64px;left:64px;color:{Y}">{tag}</div>{sym("top:56px;right:64px")}'
            f'<div style="position:absolute;left:140px;right:140px;top:280px;background:{CR};padding:70px 60px 56px;transform:rotate(-3deg);box-shadow:0 24px 50px rgba(0,0,0,.45)">'
            f'<div class="tape" style="top:-24px;left:50%;margin-left:-85px;transform:rotate(4deg)"></div>'
            f'<div class="u fit" style="font-size:86px;color:{VE};max-height:520px;overflow:hidden">{titulo}</div>'
            + (f'<div style="font:500 32px/1.35 Inter;color:{VE};margin-top:30px;border-top:4px solid {Y};padding-top:22px">{sub}</div>' if sub else "")
            + f'</div><div class="sw" style="left:64px;color:{CR}">@enterharvest · arraste →</div></div>')


# ---------------- 2. Faixa de dados ----------------
def faixa(ft, titulo, sub, tag, data=None):
    topo = (f'<div style="position:absolute;top:0;left:0;right:0;height:{430 if data else 620}px;{foto(ft)}">{marca_foto(ft)}</div>'
            f'<div style="position:absolute;top:0;left:0;right:0;height:{430 if data else 620}px;background:linear-gradient(180deg,rgba(14,26,18,.15),rgba(31,43,34,1))"></div>')
    if data:
        return (f'<div class="s fx" style="background:{VE}">{topo}'
                f'<div class="box" style="left:50px;right:50px;top:150px;bottom:50px">{inf(*data, True)}</div></div>')
    return (f'<div class="s fx" style="background:{VE}">{topo}'
            f'<img src="data:image/png;base64,{LN}" style="position:absolute;top:56px;left:64px;height:44px">'
            f'<div class="tg" style="position:absolute;top:66px;right:64px;color:{Y}">{tag}</div>'
            f'<div class="fit" style="position:absolute;top:460px;left:64px;right:64px;height:560px;font:800 82px/1.14 U;color:{CR};letter-spacing:-2px">{titulo}</div>'
            + (f'<div style="position:absolute;left:64px;right:64px;bottom:120px;font:500 34px/1.35 Inter;color:rgba(242,240,230,.85);border-left:6px solid {Y};padding-left:22px">{sub}</div>' if sub else "")
            + f'<div class="sw" style="left:64px;color:rgba(242,240,230,.6)">@enterharvest · arraste →</div></div>')


# ---------------- 3. Fita amarela ----------------
def fita(ft, titulo, sub, tag, data=None):
    if data:
        return (f'<div class="s fit3" style="background:{Y}">'
                f'<div style="position:absolute;right:56px;top:46px;width:280px;height:200px;{foto(ft)};border:10px solid {CR};transform:rotate(4deg);box-shadow:0 12px 26px rgba(0,0,0,.3)"></div>'
                f'<div class="tape" style="right:150px;top:30px;transform:rotate(-10deg)"></div>'
                f'<div style="position:absolute;left:50px;right:50px;top:270px;bottom:50px;background:{CR};border-radius:10px;box-shadow:0 16px 30px rgba(0,0,0,.18)">'
                f'<div class="box" style="inset:30px 30px">{inf(*data, False)}</div></div>'
                f'<div class="tg" style="position:absolute;top:70px;left:60px;color:{K}">{tag or ""}</div>'
                f'<img src="data:image/png;base64,{LC}" style="position:absolute;top:120px;left:60px;height:46px"></div>')
    return (f'<div class="s fit3" style="background:{Y}">'
            f'<div class="tg" style="position:absolute;top:64px;left:70px;color:{VE}">{tag}</div>'
            f'<img src="data:image/png;base64,{LC}" style="position:absolute;top:56px;right:70px;height:42px">'
            f'<div class="u fit" style="position:absolute;top:150px;left:70px;right:70px;height:440px;font-size:92px;color:{K}">{titulo}</div>'
            f'<div style="position:absolute;left:120px;right:120px;top:640px;height:490px;{foto(ft)};border:14px solid {CR};transform:rotate(2.5deg);box-shadow:0 20px 40px rgba(0,0,0,.3)">{marca_foto(ft)}</div>'
            f'<div class="tape" style="top:615px;left:90px;transform:rotate(-14deg)"></div><div class="tape" style="top:1090px;right:80px;transform:rotate(-8deg)"></div>'
            + (f'<div style="position:absolute;left:70px;bottom:44px;max-width:760px;font:700 28px Inter;color:{K};background:{CR};padding:10px 22px;border-radius:8px">{sub}</div>' if sub else "")
            + f'<div class="sw" style="right:70px;color:{K}">arraste →</div></div>')


# ---------------- 4. Cinema ----------------
def cinema(ft, titulo, sub, tag, data=None):
    vinheta = '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(14,26,18,.4),rgba(14,26,18,.92) 75%)"></div>'
    if data:
        return (f'<div class="s cin">{fundo(ft)}{vinheta}<div style="position:absolute;inset:0;background:rgba(14,26,18,.45)"></div>'
                f'<div class="box" style="inset:60px 56px">{inf(*data, True)}</div></div>')
    return (f'<div class="s cin">{fundo(ft)}{vinheta}'
            f'<img src="data:image/png;base64,{LN}" style="position:absolute;top:60px;left:50%;transform:translateX(-50%);height:44px">'
            f'<div class="fit" style="position:absolute;top:300px;left:90px;right:90px;height:600px;display:flex;align-items:center;justify-content:center;text-align:center;font:500 78px/1.2 U;color:{CR};letter-spacing:-2px"><div>{titulo}</div></div>'
            f'<div style="position:absolute;bottom:200px;left:0;right:0;text-align:center"><span class="tg" style="color:{Y};border:2px solid {Y};padding:12px 26px;border-radius:40px">{tag}</span></div>'
            + (f'<div style="position:absolute;bottom:120px;left:80px;right:80px;text-align:center;font:500 30px Inter;color:rgba(242,240,230,.85)">{sub}</div>' if sub else "")
            + '<div class="sw" style="left:0;right:0;text-align:center;color:rgba(242,240,230,.6)">@enterharvest · arraste →</div></div>')


# ---------------- 5. Tela retrô ----------------
def tela(ft, titulo, sub, tag, data=None):
    alto, topo = (1010, 120) if data else (760, 230)
    tela_in = (f'<div class="box" style="inset:34px 40px">{inf(*data, True)}</div>' if data else
               f'<div class="u fit" style="position:absolute;inset:50px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:84px;color:{Y};text-shadow:0 0 24px rgba(232,185,49,.55)"><div>{titulo}</div></div>')
    return (f'<div class="s tel" style="background:{VE}"><div style="position:absolute;inset:0;{foto(ft)};opacity:.28"></div>'
            + ("" if data else f'<div class="tg" style="position:absolute;top:64px;left:64px;color:{Y}">{tag}</div>{sym("top:56px;right:64px")}')
            + f'<div style="position:absolute;left:{70 if data else 110}px;right:{70 if data else 110}px;top:{topo}px;height:{alto}px;background:#d9d2bc;border-radius:56px;box-shadow:0 30px 60px rgba(0,0,0,.5),inset 0 -14px 0 #bfb69c;padding:46px 46px 130px">'
            f'<div style="position:relative;height:100%;border-radius:50px/40px;background:radial-gradient(ellipse at 50% 40%,#2c4a33,#0E1A12 80%);box-shadow:inset 0 0 60px rgba(0,0,0,.8);overflow:hidden">'
            f'{tela_in}<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.05) 0 2px,transparent 2px 5px);pointer-events:none"></div></div>'
            f'<div style="position:absolute;bottom:42px;left:70px;display:flex;gap:18px"><span style="width:44px;height:44px;border-radius:50%;background:#a79d82"></span><span style="width:44px;height:44px;border-radius:50%;background:#a79d82"></span></div>'
            f'<div style="position:absolute;bottom:50px;right:70px;width:200px;height:28px;background:repeating-linear-gradient(90deg,#a79d82 0 8px,transparent 8px 16px)"></div></div>'
            + ("" if data else (f'<div style="position:absolute;left:64px;right:64px;bottom:110px;text-align:center;font:600 34px Inter;color:{CR}">{sub}</div>' if sub else "")
               + '<div class="sw" style="left:0;right:0;text-align:center;color:rgba(242,240,230,.6)">@enterharvest · arraste →</div>')
            + '</div>')


# ---------------- 6. Celular ----------------
def celular(ft, titulo, sub, tag, data=None):
    chamada = sub or tag
    if data:
        tela_in = f'<div class="box" style="left:22px;right:22px;top:120px;bottom:30px;background:#fff;border-radius:16px">{inf(*data, False)}</div>'
    else:
        tela_in = (f'<div style="position:absolute;left:26px;right:26px;top:126px;height:600px;border-radius:18px;{foto(ft)};overflow:hidden">'
                   f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 25%,rgba(14,26,18,.94))"></div>'
                   f'<div class="u fit" style="position:absolute;left:26px;right:26px;bottom:26px;height:330px;display:flex;align-items:flex-end;font-size:50px;color:{CR}"><div>{titulo}</div></div></div>'
                   f'<div style="position:absolute;left:30px;right:30px;top:748px;display:flex;gap:26px;font:700 30px Inter;color:{CR}"><span>♡</span><span>◯</span><span>➤</span><span style="margin-left:auto;color:{Y}">▮</span></div>'
                   f'<div style="position:absolute;left:30px;right:30px;top:806px;font:600 24px Inter;color:{CR}">{tag} · salve para depois</div>')
    return (f'<div class="s cel">{fundo(ft)}<div style="position:absolute;inset:0;background:rgba(14,26,18,.62)"></div>'
            f'<div class="u fit" style="position:absolute;top:66px;left:64px;right:64px;height:{150 if data else 200}px;font-size:60px;color:{CR}">{chamada if not data else "Salve este infográfico"}</div>'
            f'<div style="position:absolute;left:{200 if data else 250}px;top:{240 if data else 320}px;width:{680 if data else 580}px;height:{1180 if data else 1060}px;border-radius:70px;background:#0E1A12;border:4px solid rgba(232,185,49,.9);box-shadow:0 0 70px rgba(232,185,49,.45);transform:rotate(-4deg)">'
            f'<div style="width:150px;height:34px;border-radius:20px;background:#000;margin:26px auto 0"></div>'
            f'<div style="position:absolute;left:30px;top:76px;display:flex;align-items:center;gap:14px"><div style="width:34px;height:34px;border-radius:50%;background:{VE};border:2px solid {Y}"></div><span style="font:700 24px Inter;color:{CR}">enterharvest</span></div>'
            f'{tela_in}</div></div>')


FUNCS = dict(bilhete=bilhete, faixa=faixa, fita=fita, cinema=cinema, tela=tela, celular=celular)


def capa(estilo, ft, titulo, sub, tag):
    return FUNCS[estilo](ft, titulo, sub, tag)


def infografico(estilo, ft, title, sub, body, q, src):
    return FUNCS[estilo](ft, None, None, None, data=(title, sub, body, q, src))
