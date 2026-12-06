import base64, pathlib, random, re
from playwright.sync_api import sync_playwright

R = pathlib.Path(__file__).parent
A = R / "assets/logos"
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
LN, LC = b64(A/"enter-harvest-horizontal-negativo.png"), b64(A/"enter-harvest-horizontal-cor.png")
SYM = b64(A/"simbolo-negativo.png")
FONTS = "".join(f"@font-face{{font-family:U;font-weight:{w};src:url(data:font/woff2;base64,{b64(R/f'assets/fonts/unbounded-latin-{w}-normal.woff2')})}}" for w in (500, 700, 800))
VE, VM, VC, AM, CR, PC = "#1F2B22", "#2F6B3A", "#6FAA5F", "#E8B931", "#F2F0E6", "#0E1A12"
BASE = FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:Inter}
.s{width:1080px;height:1350px;position:relative;overflow:hidden}.lg{height:46px}"""

# ---------- R1: editorial tipográfico ----------
R1 = """.s{padding:64px 64px}.cr{background:#F2F0E6;color:#1F2B22}.ve{background:#1F2B22;color:#F2F0E6}.vm{background:#2F6B3A;color:#F2F0E6}
.tl,.tr,.bl,.br{position:absolute;font:600 22px/1.3 Inter;text-transform:uppercase;letter-spacing:1px}
.tl{top:60px;left:64px}.tr{top:60px;right:64px;text-align:right}.bl{bottom:60px;left:64px}.br{bottom:52px;right:64px;font:400 64px Inter}
.big{position:absolute;left:64px;right:64px;top:230px;font:800 132px/.98 U;letter-spacing:-5px;text-transform:lowercase}
.a{color:#E8B931}.cr .a{color:#2F6B3A}u{text-decoration-thickness:12px;text-underline-offset:14px}
.ring{border:7px solid currentColor;border-radius:50%;padding:0 34px;display:inline-block;transform:rotate(-4deg)}
.box{background:#E8B931;color:#1F2B22;padding:0 18px;border-radius:14px}"""
def r1(cls, big, tl="Enter Harvest", tr="Carreira<br>no agro", bl="", top=230, size=132):
    return f'<div class="s {cls}"><div class="tl">{tl}</div><div class="tr">{tr}</div><div class="big" style="top:{top}px;font-size:{size}px">{big}</div><div class="bl">{bl}</div><div class="br">&rarr;</div></div>'
P1 = ("01_editorial_08-12-rtv", R1, [
    r1("cr", "rtv não é só <u>vendedor.</u>", bl="Técnica.<br>Relacionamento.<br>Meta.", size=150),
    r1("ve", "é quem leva <span class=a>solução técnica</span> ao produtor.", bl="E vende junto."),
    r1("cr", "visita.<br>diagnostica.<br>recomenda.<br><span class=a>acompanha.</span>", bl="A safra inteira.", top=200, size=112),
    r1("vm", "fala com produtor, revenda e <span class=a>empresa.</span>", bl="Todo dia."),
    r1("cr", "técnica<br>+ relação<br>+ <span class=ring>meta.</span>", bl="Esse é o RTV.", top=210),
    r1("ve", "comente <span class=box>rtv</span> e receba o resumo da função.", tr="@enterharvest", bl="Siga para mais<br>carreira no agro."),
])

# ---------- R2: foto + texto branco caixa alta ----------
def scene(kind, seed):
    rnd = random.Random(seed); w, h = 1080, 1350; hz = 640 if kind != "revenda" else 760
    sky = {"noite": ("#0b120d", "#22302a"), "estrada": ("#c9cbc4", "#8d948c")}.get(kind, ("#d9dad3", "#a5aba2"))
    g = [f'<defs><linearGradient id=k x2=0 y2=1><stop offset=0 stop-color="{sky[0]}"/><stop offset=1 stop-color="{sky[1]}"/></linearGradient>'
         f'<linearGradient id=c x2=0 y2=1><stop offset=0 stop-color="#5b625b"/><stop offset=1 stop-color="#1c211d"/></linearGradient>'
         f'<filter id=n><feTurbulence baseFrequency=".9" numOctaves=2 seed="{seed}"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .16 0"/></filter></defs>',
         f'<rect width={w} height={hz} fill="url(#k)"/>', f'<rect y={hz} width={w} height={h-hz} fill="url(#c)"/>']
    if kind == "noite": g.append('<circle cx=820 cy=260 r=46 fill="#e9e7dc" opacity=.9/>')
    else: g.append(f'<circle cx={rnd.randint(200,880)} cy={hz-120} r=90 fill="#f4f3ec" opacity=.55/>')
    for i in range(7):  # serras/árvores no horizonte
        x = rnd.randint(-100, 1000); g.append(f'<ellipse cx={x} cy={hz} rx={rnd.randint(120,260)} ry={rnd.randint(20,55)} fill="#3f463f" opacity=.8/>')
    if kind in ("lavoura", "demo", "capa", "noite", "fim"):
        for i in range(-14, 15):  # linhas de plantio em perspectiva
            g.append(f'<line x1=540 y1={hz} x2={540+i*130} y2={h} stroke="#0f130f" stroke-width={3+abs(i)//3} opacity=.55/>')
    if kind == "estrada":
        g.append(f'<polygon points="520,{hz} 560,{hz} 900,{h} 180,{h}" fill="#6d716b"/>')
        g.append(f'<polygon points="537,{hz+20} 543,{hz+20} 560,{h} 520,{h}" fill="#e8e6dc" opacity=.7/>')
    if kind == "revenda":
        g.append(f'<rect x=120 y=420 width=840 height=340 fill="#4b524b"/><rect x=90 y=390 width=900 height=50 fill="#2c322d"/>')
        for i in range(4): g.append(f'<rect x={170+i*200} y=520 width=140 height=240 fill="#1b201c"/>')
    if kind == "demo":
        g.append(f'<rect x=300 y={hz-60} width=480 height=90 rx=10 fill="#1b201c"/><rect x=330 y={hz-110} width=150 height=60 fill="#2a302b"/>')
    g.append(f'<rect width={w} height={h} filter="url(#n)"/>')
    g.append('<rect width=1080 height=1350 fill="#1F2B22" opacity=.18/>')  # leve tom da marca
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350">{"".join(g)}</svg>'
    svg = re.sub(r'(\s[\w:-]+)=([^\s"\'>/]+)', r'\1="\2"', svg)
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
R2 = """.s{background-size:cover}.sh{position:absolute;inset:0;background:linear-gradient(#0E1A12cc,#0E1A1200 45%,#0E1A1200 75%,#0E1A12aa)}
.t{position:absolute;top:84px;left:0;right:0;text-align:center;color:#fff;text-transform:uppercase}
.sm{font:700 30px Inter;letter-spacing:3px}.bg{font:800 104px/1 U;letter-spacing:-3px;margin-top:10px}.a{color:#E8B931}
.lg{position:absolute;left:64px;bottom:56px}.pg{position:absolute;right:64px;bottom:60px;color:#fff;font:600 24px Inter;opacity:.85}
.tag{position:absolute;left:64px;bottom:130px;color:#fff;font:600 26px Inter;opacity:.8}"""
def r2(kind, sm, bg, i, n, tag=""):
    return f'<div class="s" style="background-image:url({scene(kind, i)})"><div class="sh"></div><div class="t"><div class="sm">{sm}</div><div class="bg">{bg}</div></div><div class="tag">{tag}</div><img class="lg" src="data:image/png;base64,{LN}"><div class="pg">{i:02d}/{n:02d}</div></div>'
st = [("capa", "um dia de", "<span class=a>RTV</span> no campo", "Deslize &rarr;"), ("estrada", "6h", "estrada", "A primeira visita começa cedo."),
      ("lavoura", "manhã", "na <span class=a>lavoura</span>", "Avaliação e recomendação."), ("revenda", "almoço", "na revenda", "Pedido, estoque e balcão."),
      ("demo", "tarde", "<span class=a>demo</span> de produto", "Dois produtores novos."), ("noite", "noite", "relatório", "CRM e agenda de amanhã."),
      ("fim", "e você?", "<span class=a>encararia</span> essa rotina?", "Comenta aqui &darr;")]
P2 = ("02_foto_14-12-dia-de-rtv", R2, [r2(k, a, b, i + 1, len(st), t) for i, (k, a, b, t) in enumerate(st)])

# ---------- R3: verde com brilho, quiz ----------
R3 = """.s{background:radial-gradient(circle at 50% 38%,#3d8a48 0%,#2F6B3A 22%,#1F2B22 58%,#0E1A12 100%);color:#F2F0E6;padding:64px}
.s:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,transparent 0 120px,rgba(111,170,95,.05) 120px 124px)}
.hd{position:relative;display:flex;justify-content:space-between;align-items:center}.pill{border:2px solid #6FAA5F;border-radius:40px;padding:8px 22px;font:600 22px Inter;color:#cfe3c6}
h1{position:relative;text-align:center;font:800 84px/1.05 U;margin-top:70px;text-shadow:0 0 40px rgba(111,170,95,.55)}.a{color:#E8B931;text-shadow:0 0 30px rgba(232,185,49,.6)}
.coin{position:relative;margin:60px auto 0;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#8fcf7f,#2F6B3A 60%,#16301c);
 box-shadow:0 0 120px rgba(111,170,95,.6),inset 0 -20px 40px rgba(0,0,0,.4),inset 0 10px 30px rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center}
.coin img{width:250px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.4))}
.card{position:relative;margin:56px auto 0;width:860px;background:rgba(255,255,255,.06);border:2px solid rgba(111,170,95,.55);border-radius:36px;padding:56px;
 box-shadow:0 0 60px rgba(111,170,95,.25);backdrop-filter:blur(4px)}
.ic{width:150px;height:150px;border-radius:32px;background:linear-gradient(145deg,#6FAA5F,#2F6B3A);box-shadow:0 0 40px rgba(111,170,95,.6);display:flex;align-items:center;justify-content:center;margin-bottom:40px}
.ct{font:700 50px U;margin-bottom:24px}.cb{font:500 40px/1.4 Inter;color:#dfe9da}
.opt{display:flex;align-items:center;gap:28px;background:rgba(255,255,255,.06);border:2px solid rgba(111,170,95,.5);border-radius:28px;padding:30px 36px;margin-top:26px;font:700 44px U}
.opt b{width:76px;height:76px;border-radius:50%;background:#E8B931;color:#1F2B22;display:flex;align-items:center;justify-content:center;font:800 38px U}
.ft{position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;font:600 24px Inter;color:#cfe3c6}"""
ICON = {"clip": '<rect x="22" y="14" width="56" height="72" rx="8" fill="none" stroke="#F2F0E6" stroke-width="7"/><path d="M36 40h28M36 54h28M36 68h18" stroke="#F2F0E6" stroke-width="7" stroke-linecap="round"/>',
        "mega": '<path d="M18 42v18h14l30 18V24L32 42z" fill="#F2F0E6"/><path d="M72 36q10 14 0 28" stroke="#F2F0E6" stroke-width="7" fill="none" stroke-linecap="round"/>',
        "leaf": '<path d="M20 80C20 40 46 18 84 18c0 40-24 64-64 62z" fill="#F2F0E6"/><path d="M24 76L64 36" stroke="#2F6B3A" stroke-width="7" stroke-linecap="round"/>',
        "alvo": '<circle cx="50" cy="50" r="32" fill="none" stroke="#F2F0E6" stroke-width="7"/><circle cx="50" cy="50" r="16" fill="none" stroke="#F2F0E6" stroke-width="7"/><circle cx="50" cy="50" r="5" fill="#F2F0E6"/>',
        "chat": '<path d="M16 22h68v44H44L28 80V66H16z" fill="none" stroke="#F2F0E6" stroke-width="7" stroke-linejoin="round"/><path d="M32 40h36M32 52h22" stroke="#F2F0E6" stroke-width="7" stroke-linecap="round"/>'}
def r3(inner, i, n, tag="Carreira no agro"):
    return f'<div class="s"><div class="hd"><img class="lg" src="data:image/png;base64,{LN}"><span class="pill">{tag}</span></div>{inner}<div class="ft"><span>enterharvest.com.br</span><span>{i:02d}/{n:02d}</span></div></div>'
def card(ic, t, b): return f'<div class="card"><div class="ic"><svg width=100 height=100 viewBox="0 0 100 100">{ICON[ic]}</svg></div><div class="ct">{t}</div><div class="cb">{b}</div></div>'
P3 = ("03_brilho_10-12-quiz-funcoes", R3, [
    r3('<h1>Assistente, promotor ou <span class=a>RTV</span>?</h1><div class="coin"><img src="data:image/png;base64,' + SYM + '"></div><h1 style="font-size:52px;margin-top:60px">Qual é a diferença?</h1>', 1, 5),
    r3('<h1 style="font-size:64px">Porta de entrada <span class=a>1</span></h1>' + card("clip", "Assistente de vendas", "Apoia o time comercial: pedido, cadastro e retorno ao cliente. Aprende o portfólio por dentro."), 2, 5),
    r3('<h1 style="font-size:64px">Porta de entrada <span class=a>2</span></h1>' + card("mega", "Promotor", "Está no ponto de venda e no campo. Faz o produto aparecer e ser lembrado pelo produtor."), 3, 5),
    r3('<h1 style="font-size:64px">O destino <span class=a>3</span></h1>' + card("leaf", "RTV", "Atende o produtor, faz a recomendação técnica e fecha negócio. Muitos começam nas portas 1 e 2."), 4, 5),
    r3('<h1>Qual combina mais com <span class=a>você</span>?</h1><div style="position:relative;margin-top:60px">'
       '<div class="opt"><b>A</b>Assistente</div><div class="opt"><b>B</b>Promotor</div><div class="opt"><b>C</b>RTV</div></div>'
       '<h1 style="font-size:44px;margin-top:64px">Comente <span class=a>A, B ou C</span></h1>', 5, 5),
])

# ---------- R4: infográfico em blocos numerados ----------
R4 = """.s{background:#fff;color:#1F2B22;padding:60px 56px}.top{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #1F2B22;padding-bottom:22px}
.top span{font:700 22px Inter;letter-spacing:2px;text-transform:uppercase}h1{font:800 62px/1.05 U;margin:30px 0 8px;letter-spacing:-1.5px}h1 i{font-style:normal;color:#2F6B3A}
.sub{font:500 28px Inter;color:#4b5a4e;margin-bottom:30px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.b{position:relative;border-radius:30px;padding:30px 30px 28px;color:#F2F0E6;overflow:hidden;min-height:290px;box-shadow:0 14px 0 rgba(31,43,34,.18)}
.n{position:absolute;right:-6px;top:-40px;font:800 270px/1 U;color:rgba(255,255,255,.13)}.bt{font:800 44px U;position:relative}.bs{font:600 26px Inter;opacity:.9;margin:8px 0 26px;position:relative}
.m{display:grid;grid-template-columns:repeat(12,1fr);gap:5px;position:relative}.m div{height:62px;border-radius:8px;background:rgba(255,255,255,.16);font:700 18px Inter;display:flex;align-items:flex-end;justify-content:center;padding-bottom:6px}
.m .p{background:#E8B931;color:#1F2B22}.m .v{background:rgba(14,26,18,.55)}
.k{display:flex;gap:30px;margin-top:28px;font:600 24px Inter;align-items:center}.k i{display:inline-block;width:26px;height:26px;border-radius:6px;margin-right:10px;vertical-align:-5px}
.q{margin-top:24px;background:#1F2B22;color:#F2F0E6;border-radius:24px;padding:28px 36px;font:600 34px/1.3 Inter}.q b{color:#E8B931}.src{font:500 22px Inter;color:#6b776d;margin-top:18px}"""
MES = "JFMAMJJASOND"
def blk(n, bg, t, s, peaks, vale=(10, 11)):
    cells = "".join(f'<div class="{"p" if i in peaks else "v" if i in vale else ""}">{MES[i]}</div>' for i in range(12))
    return f'<div class="b" style="background:{bg}"><div class="n">{n}</div><div class="bt">{t}</div><div class="bs">{s}</div><div class="m">{cells}</div></div>'
info = (f'<div class="s"><div class="top"><img class="lg" src="data:image/png;base64,{LC}"><span>Mercado e dados</span></div>'
        '<h1>O calendário da safra é o calendário das <i>contratações</i></h1><div class="sub">Admissões em funções comerciais do agro, média 2023–2025</div><div class="grid">'
        + blk(1, VC, "Centro-Oeste", "Pico em jan–fev e agosto", (0, 1, 7)) + blk(2, VM, "Sul", "Pico em março", (2,))
        + blk(3, VE, "Sudeste", "Pico em mar–abr e agosto", (2, 3, 7)) + blk(4, PC, "Todas as regiões", "Contratam menos em nov–dez", ())
        + '</div><div class="k"><span><i style="background:#E8B931"></i>Pico de admissões</span><span><i style="background:#3b453d"></i>Vale</span></div>'
        '<div class="q">Na sua região, quando as revendas mais contratam? <b>Conta aqui.</b></div><div class="src">Fonte: Novo CAGED, microdados, média 2023–2025 · @enterharvest</div></div>')
P4 = ("04_infografico_15-12-calendario-safra", R4, [info])

if __name__ == "__main__":
    out = R/"png2"; out.mkdir(exist_ok=True)
    for f in out.glob("*.png"): f.unlink()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for slug, css, slides in (P1, P2, P3, P4):
            for i, h in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{css}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(200)
                pg.screenshot(path=str(out/f"{slug}_{i:02d}.png"))
        b.close()
    print(len(list(out.glob("*.png"))))
