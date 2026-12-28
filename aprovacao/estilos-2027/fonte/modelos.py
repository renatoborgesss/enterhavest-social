"""10 modelos novos para aprovação (carrossel e infográfico, 1080x1350).
Gera um HTML por peça em ./html. Depois: node render.js"""
import math, pathlib
H = pathlib.Path(__file__).resolve().parent
OUT = H / "html"; OUT.mkdir(exist_ok=True)
FT = "../../../../assets/fotos/"; AS = "../assets/"; UB = "../../../../gerador/assets/fonts/"
VE, VM, VC, Y, CR, K, W = "#1F2B22", "#2F6B3A", "#6FAA5F", "#E8B931", "#F2F0E6", "#0E1A12", "#FFFFFF"

face = lambda f, w, u: f"@font-face{{font-family:'{f}';font-weight:{w};src:url({u})}}"
BASE = ("".join(face("U", w, f"{UB}unbounded-latin-{w}-normal.woff2") for w in (500, 700, 800))
        + "".join(face("B", w, f"{AS}big-shoulders-latin-{w}-normal.woff2") for w in (700, 900))
        + "".join(face("S", w, f"{AS}big-shoulders-stencil-latin-{w}-normal.woff2") for w in (700, 900))
        + face("Mao", 700, f"{AS}kalam-latin-700-normal.woff2")
        + face("I", "100 900", f"{AS}inter-latin-wght-normal.woff2")
        + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:I;font-weight:500}
.p{position:absolute}.u{font-family:U;letter-spacing:-.035em}.b{font-family:B;font-weight:900;text-transform:uppercase}
svg{position:absolute;left:0;top:0;overflow:visible}""")

# largura -> ajusta o corpo de cada .fw para a largura do bloco
FIT = """<script>document.fonts.ready.then(()=>{document.querySelectorAll('.fw').forEach(e=>{const w=+e.dataset.w;e.style.fontSize='400px';e.style.fontSize=(400*w/e.offsetWidth)+'px'});document.body.dataset.ok=1})</script>"""

def salva(nome, corpo, css="", bg=VE):
    (OUT / f"{nome}.html").write_text(f'<!doctype html><meta charset=utf-8><style>{BASE}{css}</style><div class=s style="background:{bg}">{corpo}</div>{FIT}')

def logo(v, x, y, w=300, extra=""):
    return f'<img class=p src="{AS}logo-{v}.png" style="left:{x}px;top:{y}px;width:{w}px;{extra}">'
def simb(v, x, y, w=84):
    return f'<img class=p src="{AS}simbolo-{v}.png" style="left:{x}px;top:{y}px;width:{w}px">'
def t(x, y, w, css, txt, cls=""):
    return f'<div class="p {cls}" style="left:{x}px;top:{y}px;width:{w}px;{css}">{txt}</div>'

# conteúdo comum aos 7 carrosséis
T1 = "Se ele chama o sócio, o filho ou o gerente para ouvir, a conversa ficou séria."
T2 = "Repita a proposta para os dois."

# ---------------------------------------------------------------- 1. Foto limpa
salva("01-foto-limpa_capa",
  f'<img class=p src="{FT}trator-pulverizando-aereo.jpg" style="width:2026px;height:1350px;left:-440px;top:-40px;height:1400px;object-fit:cover">'
  f'<div class=p style="left:0;right:0;bottom:0;height:720px;background:linear-gradient({K}00,{K}b0 55%)"></div><div class=p style="left:0;right:0;top:0;height:240px;background:linear-gradient({K}a0,{K}00)"></div>'
  + logo("branco", 72, 72, 360)
  + t(72, 870, 940, f"font-weight:700;font-size:80px;line-height:1.14;color:{W}", "5 sinais de que<br>o produtor quer<br>comprar", "u")
  + t(72, 1210, 800, f"font-size:40px;font-weight:600;color:{W}", "Percebeu? Hora de fechar."))
salva("01-foto-limpa_interno",
  f'<img class=p src="{FT}celular-curral.jpg" style="width:1080px;left:0;top:300px">'
  f'<div class=p style="left:0;top:0;width:1080px;height:302px;background:#17130f"></div><div class=p style="left:0;top:300px;width:1080px;height:200px;background:linear-gradient(#17130f,#17130f00)"></div>'
  + logo("branco", 72, 72, 300)
  + t(72, 156, 940, f"font-weight:700;font-size:80px;line-height:1.1;color:{W}", "3. Chama alguém", "u")
  + t(72, 278, 850, f"font-size:40px;line-height:1.35;color:{W}", f"{T1} <b>{T2}</b>"), bg="#17130f")

# ---------------------------------------------------------------- 2. Recorte
brinco = lambda x, y, s, n, r=8: (f'<svg width=1080 height=1350><g transform="translate({x},{y}) rotate({r}) scale({s})">'
  f'<path d="M-15,-92 Q-15,-104 0,-104 Q15,-104 15,-92 L20,-58 L72,-34 Q80,-30 80,-20 L80,78 Q80,90 68,90 L-68,90 Q-80,90 -80,78 L-80,-20 Q-80,-30 -72,-34 L-20,-58Z" fill="{Y}"/>'
  f'<circle cx=0 cy=-80 r=9 fill="{K}"/><text x=0 y=70 text-anchor=middle font-family=U font-weight=800 font-size=108 fill="{K}">{n}</text></g></svg>')
salva("02-recorte_capa",
  t(56, 150, 968, f"font-weight:700;font-size:64px;line-height:1.12;color:{CR}", "5 sinais de que<br>o produtor quer", "u")
  + t(56, 300, 968, f"font-weight:800;line-height:1.1;color:{CR};white-space:nowrap", "<span class=fw data-w=968>COMPRAR</span>", "u")
  + f'<img class=p src="{AS}vaca.png" style="width:1080px;left:40px;top:395px">'
  + brinco(728, 700, 1.25, 5) + logo("branco", 56, 56), bg=VM)
salva("02-recorte_interno",
  t(56, 150, 968, f"font-weight:800;line-height:1.02;color:{VM};white-space:nowrap", "<span class=fw data-w=968>CHAMA</span><br><span class=fw data-w=968>ALGUÉM</span>", "u")
  + f'<img class=p src="{AS}homem.png" style="width:640px;left:452px;top:452px">'
  + brinco(150, 720, 1.05, 3, -6)
  + t(56, 868, 376, f"font-size:38px;line-height:1.32;color:{VE}", f"{T1}<br><b style='display:block;margin-top:26px'>{T2}</b>")
  + simb("cor", 56, 56), bg=CR)

# ---------------------------------------------------------------- 3. Coluna
# A palavra que importa sobe na vertical, na altura da página. O resto lê na horizontal.
vert = lambda txt, c, x: (f'<div class="p b" style="left:{x}px;top:1294px;transform-origin:0 0;transform:rotate(-90deg);white-space:nowrap;line-height:.8;color:{c}">'
                          f'<span class=fw data-w=1238 style="display:inline-block;line-height:.8">{txt}</span></div>')
salva("03-coluna_capa",
  t(56, 48, 600, f"font-size:150px;line-height:1.06;color:{CR}", "5 sinais<br>de que o<br>produtor<br>quer", "b")
  + vert("comprar", Y, 774) + logo("negativo", 56, 1250), bg=VE)
salva("03-coluna_interno",
  t(56, 48, 600, f"font-size:152px;line-height:.95;color:{VE}", "3. Chama", "b")
  + t(56, 660, 540, f"font-size:46px;line-height:1.3;color:{VE}", f"{T1}<br><b style='display:block;margin-top:28px'>{T2}</b>")
  + vert("alguém", VM, 724) + logo("cor", 56, 1250), bg=CR)

# ---------------------------------------------------------------- 4. Talão de pedido
def talao(miolo):
    furos = "".join(f'<circle cx={60+i*48} cy=46 r=11 fill="{VE}"/>' for i in range(21))
    return (f'<div class=p style="left:0;top:0;width:1080px;height:1350px;background:{VE}"></div>'
            f'<div class=p style="left:34px;top:26px;width:1026px;height:1306px;background:{Y}"></div>'
            f'<div class=p style="left:20px;top:0;width:1026px;height:1312px;background:{CR}"></div>'
            f'<svg width=1080 height=1350><g clip-path="inset(0)">{furos}</g><line x1=20 x2=1046 y1=88 y2=88 stroke="{VM}" stroke-width=3 stroke-dasharray="14 10"/></svg>{miolo}')
visto = lambda x, y, s=1: f'<path transform="translate({x},{y}) scale({s})" d="M-24,2 Q-12,14 -6,26 Q6,-14 34,-34" fill="none" stroke="{VM}" stroke-width=9 stroke-linecap=round stroke-linejoin=round />'
L = lambda x1, y1, x2, y2, w=3: f'<line x1={x1} y1={y1} x2={x2} y2={y2} stroke="{VM}" stroke-width={w} />'
itens = ["pergunta da entrega", "pede para repetir", "chama alguém", "", ""]
y0, rh = 690, 90
lin = "".join(L(70, y0 + i*rh, 996, y0 + i*rh) for i in range(6)) + L(170, y0-54, 170, y0+5*rh) + L(866, y0-54, 866, y0+5*rh)
lin += L(70, y0-54, 996, y0-54) + L(70, y0-54, 70, y0+5*rh) + L(996, y0-54, 996, y0+5*rh)
lin += "".join(visto(928, y0+i*rh+46) for i in range(3))
rot = f"font-size:30px;font-weight:600;color:{VM}"
corpo = logo("cor", 70, 130, 330) + t(700, 128, 296, f"font-family:U;font-weight:700;font-size:36px;color:{VM};text-align:right", "Pedido")
corpo += t(70, 228, 926, f"font-weight:700;font-size:76px;line-height:1.1;color:{VE}", "5 sinais de que<br>o produtor<br>quer comprar", "u")
corpo += t(94, y0-46, 70, rot, "Nº") + t(196, y0-46, 500, rot, "Sinal do produtor") + t(892, y0-46, 100, rot, "Viu?")
corpo += "".join(t(104, y0+i*rh+20, 60, f"font-family:U;font-weight:700;font-size:36px;color:{VE}", i+1) + t(200, y0+i*rh+12, 660, f"font-family:Mao;font-size:50px;color:{K};line-height:1.4", s) for i, s in enumerate(itens))
corpo += t(70, 1206, 700, f"font-size:32px;font-weight:600;color:{VE}", "Faltam dois. Arraste para completar.")
salva("04-talao_capa", talao(corpo + f"<svg width=1080 height=1350>{lin}</svg>"))
campo = lambda y, h, r: L(70, y, 996, y) + L(70, y+h, 996, y+h) + L(70, y, 70, y+h) + L(996, y, 996, y+h)
corpo = simb("cor", 70, 128) + t(600, 128, 396, f"font-family:U;font-weight:700;font-size:36px;color:{VM};text-align:right", "Pedido, linha 3")
corpo += t(94, 236, 600, rot, "Sinal do produtor") + t(94, 290, 880, f"font-family:Mao;font-size:124px;line-height:1.3;color:{K};white-space:nowrap", "chama alguém")
corpo += t(94, 536, 600, rot, "O que acontece") + t(94, 590, 870, f"font-size:46px;line-height:1.34;color:{VE}", T1)
corpo += t(94, 856, 600, rot, "O que fazer") + t(94, 910, 870, f"font-size:46px;font-weight:700;line-height:1.34;color:{VE}", T2)
corpo += t(94, 1074, 700, rot, "Visto do vendedor") + f'<svg width=1080 height=1350>{campo(216,300,0)}{campo(516,320,0)}{campo(836,218,0)}{campo(1054,188,0)}{visto(520,1160,2.3)}</svg>'
salva("04-talao_interno", talao(corpo))

# ---------------------------------------------------------------- 5. Talhões (vista aérea)
def listras(id, c1, c2, ang, w=26, gros=.5):
    return f'<pattern id={id} width={w} height={w} patternUnits=userSpaceOnUse patternTransform="rotate({ang})"><rect width={w} height={w} fill="{c1}"/><rect width={w*gros} height={w} fill="{c2}"/></pattern>'
DEFS = ("<defs>" + listras("a", VM, VE, 24) + listras("b", VC, VM, -38, 30) + listras("c", CR, VC, 68, 34, .28) + listras("d", VE, VM, -12, 40, .3)
        + listras("e", VM, VC, 90, 22, .4) + "</defs>")
def pivo(cx, cy, r, sel, num=False):
    g = f'<circle cx={cx} cy={cy} r={r+16} fill="{CR}"/>'
    for i in range(5):
        a0, a1 = [math.radians(-90 + 72*k) for k in (i, i+1)]
        p = f'M{cx},{cy}L{cx+r*math.cos(a0):.1f},{cy+r*math.sin(a0):.1f}A{r},{r} 0 0 1 {cx+r*math.cos(a1):.1f},{cy+r*math.sin(a1):.1f}Z'
        on = i+1 in sel
        g += f'<path d="{p}" fill="{Y if on else (VM if i%2 else VC)}" stroke="{CR}" stroke-width=10 stroke-linejoin=round />'
        am = (a0+a1)/2
        if not on:
            for k in range(1, 7):
                rr = r*k/7
                g += f'<path d="M{cx+rr*math.cos(a0+.06):.1f},{cy+rr*math.sin(a0+.06):.1f}A{rr},{rr} 0 0 1 {cx+rr*math.cos(a1-.06):.1f},{cy+rr*math.sin(a1-.06):.1f}" fill=none stroke="{VE}" stroke-opacity=.35 stroke-width=5 />'
        if num or on or sel == [1]:
            g += f'<text x={cx+r*.62*math.cos(am):.0f} y={cy+r*.62*math.sin(am)+r*.13:.0f} text-anchor=middle font-family=U font-weight=800 font-size={r*.36:.0f} fill="{K if on or i%2==0 else CR}">{i+1}</text>'
    ar = math.radians(198); dx, dy = math.cos(ar), math.sin(ar)
    g += f'<line x1={cx} y1={cy} x2={cx+r*.97*dx:.0f} y2={cy+r*.97*dy:.0f} stroke="{K}" stroke-width=11 />'
    for k in range(1, 6):
        x, y = cx+r*k*.19*dx, cy+r*k*.19*dy
        g += f'<rect x={x-9:.0f} y={y-20:.0f} width=18 height=40 rx=5 fill="{K}" transform="rotate({math.degrees(ar):.0f} {x:.0f} {y:.0f})"/>'
    return g + f'<circle cx={cx} cy={cy} r=20 fill="{K}"/><circle cx={cx} cy={cy} r=8 fill="{Y}"/>'
copa = lambda pts: "".join(f'<circle cx={x} cy={y} r={q} fill="{VE}"/><circle cx={x-q*.25:.0f} cy={y-q*.25:.0f} r={q*.55:.0f} fill="{VC}"/>' for x, y, q in pts)
poli = lambda pts, f: f'<polygon points="{pts}" fill="{f}" stroke="{CR}" stroke-width=14 stroke-linejoin=round />'
salva("05-talhoes_capa",
  f'<svg width=1080 height=1350>{DEFS}'
  + poli("-20,-20 420,-20 330,330 -20,250", "url(#b)") + poli("420,-20 1100,-20 1100,470 330,330", "url(#a)")
  + poli("-20,250 330,330 210,800 -20,740", "url(#c)") + poli("330,330 1100,470 1100,800 210,800", "url(#e)")
  + poli("-20,700 1100,700 1100,1370 -20,1370", VE)
  + pivo(640, 372, 318, [1]) + copa([(66,196,34),(120,226,26),(236,640,36),(178,664,24),(1010,640,38),(1046,590,26)]) + '</svg>'
  + t(64, 772, 960, f"font-weight:700;font-size:86px;line-height:1.1;color:{CR}", "5 sinais de que<br>o produtor quer<br>comprar", "u")
  + logo("negativo", 64, 1226) , bg=VE)
salva("05-talhoes_interno",
  f'<svg width=1080 height=1350>{DEFS}'
  + poli("-20,-20 1100,-20 1100,560 -20,640", "url(#a)") + poli("-20,-20 300,-20 180,640 -20,640", "url(#c)")
  + poli("-20,640 1100,560 1100,1370 -20,1370", VE) + pivo(700, 200, 440, [3]) + copa([(70,560,36),(130,590,26),(1030,560,34)]) + '</svg>'
  + t(64, 740, 960, f"font-weight:700;font-size:86px;line-height:1.1;color:{CR}", "Chama alguém", "u")
  + t(64, 868, 900, f"font-size:44px;line-height:1.36;color:{CR}", f"{T1}<br><b style='display:block;margin-top:22px;color:{Y}'>{T2}</b>")
  + simb("negativo", 64, 1220), bg=VE)

# ---------------------------------------------------------------- 6. Porteira
def cena(ab, sol):
    """ab: 0 fechada, 1 aberta. A porteira gira no mourão da esquerda."""
    hx, top, bot = 118, 742, 1180
    ang = ab * math.radians(82); wid = 844*math.cos(ang); prof = math.sin(ang)
    ex = hx + wid; et, eb = top - 0 + 0*prof + 60*prof*-1, bot + 96*prof
    et = top - 60*prof
    g = f'<circle cx=770 cy={sol} r=150 fill="{Y}"/>'
    g += f'<path d="M0,640 Q260,560 560,630 T1080,590 V1350 H0Z" fill="{VC}"/><path d="M0,730 Q300,650 640,716 T1080,690 V1350 H0Z" fill="{VM}"/>'
    # estrada
    g += f'<path d="M560,706 Q500,820 380,940 T-40,1350 H1120 Q820,1040 650,850 Q590,770 590,708Z" fill="{CR}"/>'
    g += f'<path d="M0,1010 Q120,1000 150,1090 L60,1350 H0Z M1080,1010 Q960,1000 936,1090 L1010,1350 H1080Z" fill="{VE}"/>'
    # tábuas
    yv = lambda f, x: (top + (bot-top)*f) + (((et + (eb-et)*f) - (top + (bot-top)*f)) * ((x-hx)/max(wid, 1)))
    q = lambda f0, f1: f'<polygon points="{hx},{yv(f0,hx):.0f} {ex:.0f},{yv(f0,ex):.0f} {ex:.0f},{yv(f1,ex):.0f} {hx},{yv(f1,hx):.0f}" fill="{VE}"/>'
    g += "".join(q(.02+i*.215, .02+i*.215+.10) for i in range(5))
    m = lambda x, w: f'<polygon points="{x:.0f},{yv(0,x):.0f} {x+w:.0f},{yv(0,x+w):.0f} {x+w:.0f},{yv(1,x+w):.0f} {x:.0f},{yv(1,x):.0f}" fill="{VE}"/>'
    ew = 44*max(math.cos(ang), .55)
    g += m(ex-ew, ew) + m(hx+wid*.5-ew/2, ew*.8)
    g += f'<line x1={hx+16} y1={yv(.90,hx):.0f} x2={hx+wid*.5:.0f} y2={yv(.08,hx+wid*.5):.0f} stroke="{VE}" stroke-width=24 />'
    # mourões
    for x in (66, 962):
        g += f'<path d="M{x},700 L{x+26},676 L{x+52},700 V1262 H{x}Z" fill="{K}"/>'
    if ab == 0: g += f'<rect x=930 y=930 width=66 height=26 rx=6 fill="{Y}"/>'
    return f'<svg width=1080 height=1350>{g}</svg>'
salva("06-porteira_capa", cena(0, 660)
  + logo("cor", 64, 64) + t(64, 150, 960, f"font-weight:800;font-size:92px;line-height:1.06;color:{VE}", "5 sinais de que<br>o produtor<br>quer comprar", "u"), bg=CR)
salva("06-porteira_interno", cena(.62, 650)
  + simb("cor", 940, 64, 76) + t(64, 56, 860, f"font-weight:800;font-size:82px;line-height:1.1;color:{VE}", "3. Chama<br>alguém", "u")
  + t(64, 262, 930, f"font-size:42px;line-height:1.34;color:{VE}", f"{T1} <b>{T2}</b>"), bg=CR)

# ---------------------------------------------------------------- 7. Saca
def saca(cor, linha, miolo, tinta_esc):
    return (f'<style>.trama{{position:absolute;inset:0;background:repeating-linear-gradient(90deg,{linha}38 0 2px,transparent 2px 7px),repeating-linear-gradient(0deg,{linha}26 0 2px,transparent 2px 7px),{cor}}}</style>'
      f'<svg width=0 height=0><filter id=gasto x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".05 .09" numOctaves=3 seed=7 result=n /><feColorMatrix in=n values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -16 11.9" result=m /><feComposite in=SourceGraphic in2=m operator=in /></filter>'
      f'<filter id=pano x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".0022 .0045" numOctaves=2 seed=11 /><feGaussianBlur stdDeviation=9 /><feDiffuseLighting surfaceScale=60 lighting-color="#fff" diffuseConstant=1.22><feDistantLight azimuth=215 elevation=58 /></feDiffuseLighting></filter></svg>'
      f'<div class=trama></div><div class=p style="inset:0;filter:url(#gasto)">{miolo}</div>'
      f'<svg width=1080 height=1350 style="mix-blend-mode:multiply;opacity:.62"><rect x=-80 y=-80 width=1240 height=1510 filter="url(#pano)"/></svg>'
      f'<svg width=1080 height=1350><rect x=0 y=0 width=1080 height=74 fill="{K}" fill-opacity=.12 /><line x1=0 x2=1080 y1=40 y2=40 stroke="{tinta_esc}" stroke-width=9 stroke-dasharray="34 16"/><line x1=0 x2=1080 y1=58 y2=58 stroke="{tinta_esc}" stroke-width=5 stroke-dasharray="10 40"/></svg>')
st = lambda txt, c, w=952: f'<div style="font-family:S;font-weight:900;text-transform:uppercase;white-space:nowrap;line-height:.84;color:{c}"><span class=fw data-w={w} style="display:inline-block;line-height:.84">{txt}</span></div>'
col = lambda y, h: f'<div class=p style="left:64px;top:{y}px;width:952px;display:flex;flex-direction:column;gap:18px">{h}</div>'
salva("07-saca_capa",
  saca(CR, VE, col(124, st("5 sinais", VM) + st("de que o produtor quer", VE))
    + f'<div class=p style="left:0;top:560px;width:1080px;height:440px;background:{VM}"></div>'
    + col(660, st("comprar", CR)), VM)
  + f'<div class=p style="left:64px;top:1090px;width:952px;border-top:6px solid {VE}"></div>'
  + logo("cor", 64, 1170, 460) + t(620, 1158, 396, f"font-weight:700;font-size:34px;line-height:1.3;color:{VE};text-align:right", "Conteúdo:<br>5 sinais"), bg=CR)
salva("07-saca_interno",
  saca(VM, K, col(130, st("chama", CR) + "<div style=height:44px></div>" + st("a<span style=font-family:B>l</span>guém", CR)), Y)
  + f'<div class=p style="left:64px;top:850px;width:952px;height:420px;background:{CR};box-shadow:0 10px 22px #0E1A1266"></div>'
  + f'<svg width=1080 height=1350><rect x=80 y=866 width=920 height=388 fill=none stroke="{VM}" stroke-width=5 stroke-dasharray="20 12"/></svg>'
  + t(112, 896, 190, f"font-family:S;font-weight:900;font-size:330px;line-height:1;color:{VM}", "3")
  + t(320, 906, 650, f"font-size:42px;line-height:1.32;color:{VE}", f"{T1}<br><b style='display:block;margin-top:18px'>{T2}</b>"), bg=VM)

# ---------------------------------------------------------------- 8. Silos (dados)
UF = [("SP", 2886), ("MG", 2427), ("PR", 2158), ("MT", 1712), ("RS", 1640), ("GO", 1145), ("MS", 628)]
g, base, lw = "", 1130, 112
for i, (uf, v) in enumerate(UF):
    h = v*.2; x = 64 + i*140; c = Y if i == 0 else CR; y = base-h
    g += f'<path d="M{x},{y:.0f} L{x+lw/2},{y-34:.0f} L{x+lw},{y:.0f}Z" fill="{VC}"/><rect x={x} y={y:.0f} width={lw} height={h:.0f} fill="{c}"/>'
    g += "".join(f'<rect x={x} y={yy} width={lw} height=4 fill="{VE}" fill-opacity=.22 />' for yy in range(int(base-26), int(y)+6, -26))
    g += f'<text x={x+lw/2} y={y-54:.0f} text-anchor=middle font-family=I font-weight=700 font-size=38 fill="{CR}">{v/1000:.3f}</text>'.replace("0.628", "628")
    g += f'<text x={x+lw/2} y={base+60} text-anchor=middle font-family=U font-weight=700 font-size=38 fill="{CR}">{uf}</text>'
salva("08-silos_infografico",
  f'<svg width=1080 height=1350><rect y={base} width=1080 height=230 fill="{VM}"/>{g}</svg>'
  + logo("negativo", 64, 64)
  + t(64, 146, 960, f"font-weight:700;font-size:70px;line-height:1.1;color:{CR}", "Onde o agro mais<br>contrata no comercial", "u")
  + t(64, 318, 560, f"font-size:36px;line-height:1.35;color:{CR}", "Admissões em funções comerciais do agro, em 2025")
  + t(64, 1222, 952, f"font-size:34px;font-weight:700;color:{CR}", "Salve e envie para quem quer entrar no comercial.")
  + t(64, 1278, 952, f"font-size:28px;color:{CR}", "Fonte: Novo CAGED, 2025 (só CLT). @enterharvest"), bg=VE)

# ---------------------------------------------------------------- 9. Placas de campo
def placa(x, y, w, h, n, nome, txt, fs, ft, amar=False, haste=80):
    bg, fg = (Y, K) if amar else (CR, VE)
    s = max(8, w*.022)
    return (f'<div class=p style="left:{x+w*.2-s/2}px;top:{y+h-4}px;width:{s}px;height:{haste}px;background:{CR}"></div><div class=p style="left:{x+w*.8-s/2}px;top:{y+h-4}px;width:{s}px;height:{haste}px;background:{CR}"></div>'
            f'<div class=p style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};color:{fg};box-shadow:0 {h*.05}px {h*.12}px #0E1A1280;display:flex;flex-direction:column;justify-content:center;padding:0 {w*.06}px">'
            f'<div class=u style="font-weight:700;font-size:{fs}px;line-height:1.15;white-space:nowrap">{n}. {nome}</div><div style="font-size:{ft}px;line-height:1.25;font-weight:500">{txt}</div></div>')
salva("09-placas-de-campo_infografico",
  f'<img class=p src="{FT}soja-lavoura.jpg" style="width:1080px;left:0;top:-392px">'
  + t(64, 60, 960, f"font-weight:700;font-size:92px;line-height:1.06;color:{K}", "O funil do RTV", "u")
  + t(64, 176, 900, f"font-size:40px;line-height:1.3;font-weight:600;color:{K}", "Da lista ao pedido, uma placa de cada vez.")
  + placa(560, 330, 450, 118, 1, "Lista", "Quem você quer atender", 38, 32, haste=60)
  + placa(40, 440, 550, 134, 2, "Contato", "Ligação, mensagem, indicação", 42, 32, haste=70)
  + placa(440, 590, 590, 150, 3, "Visita", "Conhecer a fazenda e o problema", 48, 32, haste=80)
  + placa(50, 758, 600, 164, 4, "Proposta", "Solução e condições na mesa", 56, 35, haste=90)
  + placa(270, 956, 760, 216, 5, "Pedido", "Fechamento e acompanhamento", 80, 42, True, haste=110)
  + f'<div class=p style="left:0;top:1232px;width:1080px;height:118px;background:{VE}"></div>'
  + logo("negativo", 64, 1270) + t(420, 1268, 596, f"font-size:34px;font-weight:600;color:{CR};text-align:right", "Onde o seu trava? Salve."), bg=VE)

# ---------------------------------------------------------------- 10. Cerca (comparação)
rows = [("V", "Primeiro contato", "Confiança se constrói olho no olho."), ("W", "Confirmar horário", "Rápido e fica registrado."),
        ("V", "Negociação grande", "Valor alto pede conversa."), ("W", "Enviar proposta", "Ele lê quando sair da lida."),
        ("V", "Conhecer a fazenda", "O problema aparece no talhão."), ("W", "Pós-venda", "Acompanha sem atrapalhar.")]
top, rh = 316, 154
pts = "0,0 540,0 540,316 "
g = ""
for i, (c, a, b) in enumerate(rows):
    x = 800 if c == "V" else 280
    pts += f"{x},{top+i*rh} {x},{top+(i+1)*rh} "
pts += f"540,{top+6*rh} 540,1350 0,1350"
txt = "".join(
    t(56 if c == "V" else 320, top+i*rh+16, 720 if c == "V" else 704, f"text-align:{'left' if c=='V' else 'right'};color:{VE if c=='V' else CR}",
      f'<div class=b style="font-size:84px;line-height:.95;white-space:nowrap">{a}</div><div style="font-size:34px;line-height:1.2;margin-top:4px">{b}</div>') for i, (c, a, b) in enumerate(rows))
salva("10-divisa_infografico",
  f'<svg width=1080 height=1350><polygon points="{pts}" fill="{CR}"/></svg>'
  + t(56, 64, 470, f"font-size:34px;font-weight:600;color:{VE};line-height:1.25", "Quando fazer") + t(554, 64, 470, f"font-size:34px;font-weight:600;color:{CR};text-align:right;line-height:1.25", "Quando mandar")
  + f'<div class="p b" style="left:56px;top:130px;color:{VM};line-height:1;white-space:nowrap"><span class=fw data-w=296>Visita</span></div>'
  + f'<div class="p b" style="left:584px;top:130px;color:{Y};line-height:1;white-space:nowrap"><span class=fw data-w=440>WhatsApp</span></div>'
  + txt + logo("cor", 56, 1272) + t(560, 1266, 464, f"font-size:34px;font-weight:600;color:{CR};text-align:right", "Salve para a próxima visita."), bg=VE)
print(len(list(OUT.glob("*.html"))), "peças")
