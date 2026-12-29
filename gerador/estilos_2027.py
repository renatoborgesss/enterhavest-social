"""Estilos 2027 (aprovados em 28/12/2026): 4 de carrossel e 2 de infográfico.

Carrossel: foto_limpa, recorte, talao, saca.
Infográfico: silos (números com fonte), placas (etapas de um funil).

Tudo que muda de post para post é parâmetro: textos, fotos, recortes, número de slides e tema.
Os títulos se ajustam sozinhos (quebram a linha ou diminuem) e nunca passam da margem.
Os estilos antigos (capas_rodizio.py) não mudam.

Uso no código:
    import estilos_2027 as E27
    slides = E27.carrossel("talao", titulo="3 erros na primeira visita", itens=[(t, texto), ...], tag="Prospecção")
    pecas  = E27.silos(titulo=..., itens=[("SP", 2886), ...], fonte="Novo CAGED, 2025")
    E27.renderizar(slides, "saida/", "meu-post")          # gera 1080x1350 em PNG e JPG

Uso pela linha de comando (um JSON com um ou mais posts):
    python3 gerador/estilos_2027.py post.json saida/
"""
import base64, json, math, pathlib, re, sys
from functools import lru_cache
from PIL import Image, ImageStat

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
A = HERE / "assets"
FOTOS = ROOT / "assets/fotos"
RECORTES = A / "recortes"

# paleta oficial
VE, VM, VC, Y, CR, K, W = "#1F2B22", "#2F6B3A", "#6FAA5F", "#E8B931", "#F2F0E6", "#0E1A12", "#FFFFFF"
CARROSSEL = ["foto_limpa", "recorte", "talao", "saca"]
INFOGRAFICO = ["silos", "placas"]
ESTILOS = CARROSSEL + INFOGRAFICO
NOMES = {"foto_limpa": "Foto limpa", "recorte": "Recorte", "talao": "Talão de pedido", "saca": "Saca",
         "silos": "Silos", "placas": "Placas de campo"}
MAX_SLIDES = 10  # limite do Instagram

b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()


@lru_cache(None)
def _logo(nome):
    return b64(A / "logos" / nome)


def logo(fundo, x, y, w=300, simbolo=False):
    """Logo oficial pela regra da marca: colorido em fundo claro, negativo em verde escuro, branco em foto ou verde."""
    v = {"claro": "cor", "escuro": "negativo", "foto": "branco", "verde": "branco"}[fundo]
    if simbolo:
        arq = "simbolo-cor.png" if v == "cor" else "simbolo-negativo.png"
    else:
        arq = f"enter-harvest-horizontal-{v}.png"
    return f'<img class=p src="data:image/png;base64,{_logo(arq)}" style="left:{x}px;top:{y}px;width:{w}px">'


def _fonte(fam, peso, arq):
    return f"@font-face{{font-family:{fam};font-weight:{peso};src:url(data:font/woff2;base64,{b64(A / 'fonts' / arq)})}}"


@lru_cache(None)
def css_base():
    f = "".join(_fonte("U", w, f"unbounded-latin-{w}-normal.woff2") for w in (500, 700, 800))
    f += _fonte("I", "100 900", "inter-latin-wght-normal.woff2")
    f += "".join(_fonte("B", w, f"big-shoulders-latin-{w}-normal.woff2") for w in (700, 900))
    f += "".join(_fonte("S", w, f"big-shoulders-stencil-latin-{w}-normal.woff2") for w in (700, 900))
    f += _fonte("Mao", 700, "kalam-latin-700-normal.woff2")
    return f + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:I;font-weight:500}
.p{position:absolute}.u{font-family:U;letter-spacing:-.035em}.st{font-family:S;font-weight:900;text-transform:uppercase}
.enc{position:absolute}.enc .ln{display:block;white-space:nowrap}.ac{color:#E8B931}.claro .ac{color:#2F6B3A}.Lx{font-family:B}
svg{position:absolute;left:0;top:0;overflow:visible}"""


# ------------------------------------------------------------------ texto que se ajusta
def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def enc(x, y, w, h, texto, cls="u", css="", maxpx=120, minpx=40, linhas=4, lh=1.08, lfix=False):
    """Título que quebra em linhas equilibradas e escolhe o maior corpo que cabe em w x h.
    *palavra* fica em amarelo. Nunca corta: se não couber, diminui."""
    t = re.sub(r"\*([^*]+)\*", lambda m: " ".join(f"*{p}*" for p in m.group(1).split()), str(texto))
    return (f'<div class="enc {cls}" data-t="{esc(t)}" data-w={w} data-h={h} data-max={maxpx} data-min={minpx} '
            f'data-linhas={linhas} data-lh={lh} {"data-lfix=1" if lfix else ""} style="left:{x}px;top:{y}px;width:{w}px;{css}"></div>')


def cx(x, y, w, h, html, css="", minpx=30):
    """Texto corrido numa caixa: diminui o corpo até caber na altura h (mínimo minpx)."""
    return f'<div class="p cx" data-h={h} data-min={minpx} style="left:{x}px;top:{y}px;width:{w}px;{css}">{html}</div>'


FIT = r"""() => { const erros = [];
const marca = (w, lfix) => { let h = w.replace(/\*([^*]+)\*/g, '<b class=ac>$1</b>');
  if (lfix) h = h.replace(/(<[^>]*>)|([lL])/g, (m, tag, l) => tag ? tag : '<span class=Lx>' + l + '</span>'); return h; };
for (const e of document.querySelectorAll('.enc')) {
  const W = +e.dataset.w, H = +e.dataset.h, MX = +e.dataset.max, MN = +e.dataset.min, LH = +e.dataset.lh, K = +e.dataset.linhas, lf = !!e.dataset.lfix;
  const words = e.dataset.t.trim().split(/\s+/); e.style.lineHeight = LH; e.style.fontSize = '100px';
  e.innerHTML = words.map(w => `<span style="display:inline-block;white-space:pre">${marca(w, lf)}</span>`).join('<span style="display:inline-block;white-space:pre"> </span>');
  const sp = [...e.children]; const ww = []; const sw = sp.length > 1 ? sp[1].getBoundingClientRect().width : 0;
  for (let i = 0; i < sp.length; i += 2) ww.push(sp[i].getBoundingClientRect().width);
  const n = words.length, pre = [0]; for (const w of ww) pre.push(pre[pre.length - 1] + w);
  const lw = (a, b) => pre[b] - pre[a] + sw * (b - a - 1); let best = null;
  for (let k = 1; k <= Math.min(K, n); k++) {
    const dp = [...Array(k + 1)].map(() => Array(n + 1).fill(Infinity)), ct = [...Array(k + 1)].map(() => Array(n + 1).fill(0)); dp[0][0] = 0;
    for (let j = 1; j <= k; j++) for (let i = 1; i <= n; i++) for (let p = j - 1; p < i; p++) { const v = Math.max(dp[j - 1][p], lw(p, i)); if (v < dp[j][i]) { dp[j][i] = v; ct[j][i] = p; } }
    const s = Math.min(MX, 100 * W / dp[k][n], H / (LH * k * 1.02)); const lines = []; let i = n;
    for (let j = k; j > 0; j--) { const p = ct[j][i]; lines.unshift(words.slice(p, i)); i = p; }
    if (!best || s > best.s * 1.06) best = { s, lines };
  }
  e.innerHTML = best.lines.map(l => `<span class=ln>${l.map(w => marca(w, lf)).join(' ')}</span>`).join('');
  let s = Math.floor(best.s); e.style.fontSize = s + 'px';
  const over = () => e.scrollHeight > H + 1 || [...e.children].some(c => { const g = document.createRange(); g.selectNodeContents(c); return g.getBoundingClientRect().width > W + 1; });
  while (over() && s > 8) { s--; e.style.fontSize = s + 'px'; }
  e.style.height = H + 'px'; e.dataset.s = s; if (s < MN) erros.push(`título pequeno (${s}px): ${e.dataset.t.slice(0, 40)}`);
}
for (const e of document.querySelectorAll('.cx')) { const H = +e.dataset.h, MN = +e.dataset.min; let s = parseFloat(getComputedStyle(e).fontSize);
  while (e.scrollHeight > H + 1 && s > MN) { s--; e.style.fontSize = s + 'px'; }
  if (e.scrollHeight > H + 1) erros.push(`texto não cabe: ${e.textContent.slice(0, 40)}`); }
return erros; }"""


# ------------------------------------------------------------------ fotos
def _arq_foto(nome):
    p = pathlib.Path(nome)
    if p.suffix and p.exists():
        return p
    p = FOTOS / f"{nome}.jpg"
    if not p.exists():
        raise FileNotFoundError(f"foto não encontrada: {nome} (procure em assets/fotos/)")
    return p


@lru_cache(None)
def _foto_b64(nome):
    return b64(_arq_foto(nome))


def foto_css(nome, foco=(.5, .5)):
    return f"background:url(data:image/jpeg;base64,{_foto_b64(nome)}) {foco[0]*100:.0f}% {foco[1]*100:.0f}%/cover"


@lru_cache(None)
def _enquadra(nome, foco, w=1080, h=1350):
    """A foto como ficará na página (mesma conta do background-size:cover)."""
    im = Image.open(_arq_foto(nome)).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * s), math.ceil(im.height * s)))
    x = round((im.width - w) * foco[0]); y = round((im.height - h) * foco[1])
    return im.crop((x, y, x + w, y + h))


def _lum(rgb):
    c = [v / 255 for v in rgb]
    c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contraste(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


def _hex(c):
    c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def escurecer_para(nome, caixa, foco=(.5, .5), alvo=4.5, texto=W):
    """Quanto escurecer (0 a 1) a faixa atrás do texto para dar contraste `alvo` com texto branco.
    Usa os pontos mais claros da faixa (percentil 90), não a média."""
    reg = _enquadra(nome, foco).crop(caixa).convert("L")
    hist = reg.histogram(); tot = sum(hist); acc = 0; p90 = 255
    for i, n in enumerate(hist):
        acc += n
        if acc >= tot * .9:
            p90 = i; break
    for a in [x / 100 for x in range(0, 96, 2)]:
        v = round(p90 * (1 - a))
        if contraste(_hex(texto), (v, v, v)) >= alvo:
            return a
    return .95


def clara(nome, caixa, foco=(.5, .5)):
    return ImageStat.Stat(_enquadra(nome, foco).crop(caixa).convert("L")).mean[0] > 150


def cor_topo(nome, foco=(.5, .5), alvo=7.0):
    """Cor média do topo da foto, escurecida até o texto branco ter contraste `alvo`."""
    im = _enquadra(nome, foco).crop((0, 0, 1080, 60))
    r, g, b = [int(v) for v in ImageStat.Stat(im).mean]
    while contraste((255, 255, 255), (r, g, b)) < alvo and (r + g + b) > 0:
        r, g, b = int(r * .92), int(g * .92), int(b * .92)
    return f"#{r:02x}{g:02x}{b:02x}"


@lru_cache(None)
def _recorte(nome):
    p = pathlib.Path(nome)
    p = p if p.suffix and p.exists() else RECORTES / f"{nome}.png"
    if not p.exists():
        raise FileNotFoundError(f"recorte não encontrado: {nome} (crie com scripts/recortar_foto.py em gerador/assets/recortes/)")
    im = Image.open(p).convert("RGBA"); al = im.getchannel("A")
    borda = lambda caixa: max(al.crop(caixa).getdata()) > 128
    toca = {"baixo": borda((0, im.height - 2, im.width, im.height)), "dir": borda((im.width - 2, 0, im.width, im.height)),
            "esq": borda((0, 0, 2, im.height))}
    return b64(p), im.width, im.height, toca


def _numero(titulo):
    m = re.match(r"\s*(\d+)", re.sub(r"\*", "", titulo))
    return m.group(1) if m else None


def _divide(titulo, destaque):
    """Separa o título em (resto, destaque). Sem destaque, usa o trecho marcado com *...* ou a última palavra
    (sem partir o nome da marca)."""
    if not destaque:
        m = re.findall(r"\*([^*]+)\*", titulo)
        destaque = m[-1] if m else None
    t = re.sub(r"\*", "", titulo).strip()
    if not destaque and re.search(r"enter harvest\W*$", t, re.I):
        destaque = re.search(r"enter harvest\W*$", t, re.I).group(0)
    if destaque and destaque.lower() in t.lower():
        i = t.lower().rindex(destaque.lower())
        return t[:i].strip(), t[i:i + len(destaque)]
    partes = t.rsplit(" ", 1)
    return (partes[0], partes[1]) if len(partes) == 2 else ("", t)


# ================================================================== 1. FOTO LIMPA
def _fl_capa(ft, titulo, sub="", foco=(.5, .5), area="baixo", fim=False, **_):
    """Foto inteira na cor natural. Só a faixa atrás do texto escurece, o quanto for preciso."""
    if area == "topo":
        faixa = (0, 0, 1080, 560); ty = 190
    else:
        faixa = (0, 760, 1080, 1350); ty = 860 if sub else 900
    a = escurecer_para(ft, faixa, foco)
    a_logo = escurecer_para(ft, (0, 40, 600, 170), foco, alvo=3)
    grad = (f'<div class=p style="left:0;right:0;top:0;height:640px;background:linear-gradient(rgba(14,26,18,{a:.2f}) 62%,rgba(14,26,18,0))"></div>' if area == "topo" else
            f'<div class=p style="left:0;right:0;bottom:0;height:760px;background:linear-gradient(rgba(14,26,18,0),rgba(14,26,18,{a:.2f}) 38%)"></div>')
    topo = (f'<div class=p style="left:0;right:0;top:0;height:260px;background:linear-gradient(rgba(14,26,18,{a_logo:.2f}),rgba(14,26,18,0))"></div>'
            if area != "topo" and a_logo > .05 else "")
    h_tit = 300 if sub else 340
    return (f'<div class=s style="{foto_css(ft, foco)}">{grad}{topo}' + logo("foto", 72, 72, 360)
            + enc(72, ty, 936, h_tit, titulo, css=f"font-weight:700;color:{W}", maxpx=84 if not fim else 76, minpx=52, linhas=4, lh=1.12)
            + (cx(72, ty + h_tit + 22, 900, 110, esc(sub), f"font-size:40px;font-weight:600;color:{W};line-height:1.3", 34) if sub else "")
            + "</div>")


def _fl_interno(n, total, titulo, texto, ft, foco=(.5, .5), **_):
    """Topo liso na cor da própria foto, com o texto; a foto continua embaixo, sem filtro."""
    cor = cor_topo(ft, foco)
    corpo = f'<div class=p style="left:0;top:540px;width:1080px;height:810px;{foto_css(ft, foco)}"></div>'
    return (f'<div class=s style="background:{cor}">{corpo}'
            f'<div class=p style="left:0;top:540px;width:1080px;height:200px;background:linear-gradient({cor},{cor}00)"></div>'
            + logo("foto", 72, 72, 300)
            + enc(72, 150, 936, 120, f"{n}. {titulo}", css=f"font-weight:700;color:{W}", maxpx=80, minpx=46, linhas=2, lh=1.1)
            + cx(72, 286, 900, 270, texto, f"font-size:40px;line-height:1.35;color:{W}", 34)
            + f'<div class=p style="right:72px;top:84px;font:600 28px I;color:{W};opacity:.85">{n + 1}/{total}</div></div>')


# ================================================================== 2. RECORTE
def _brinco(x, y, s, n, r=8):
    fs = 108 if len(str(n)) < 2 else 80
    return (f'<svg width=1080 height=1350><g transform="translate({x},{y}) rotate({r}) scale({s})">'
            f'<path d="M-15,-92 Q-15,-104 0,-104 Q15,-104 15,-92 L20,-58 L72,-34 Q80,-30 80,-20 L80,78 Q80,90 68,90 L-68,90 Q-80,90 -80,78 L-80,-20 Q-80,-30 -72,-34 L-20,-58Z" fill="{Y}"/>'
            f'<circle cx=0 cy=-80 r=9 fill="{K}"/><text x=0 y=70 text-anchor=middle font-family=U font-weight=800 font-size={fs} fill="{K}">{n}</text></g></svg>')


def _img_recorte(nome, x, y, w):
    """Se o recorte foi cortado na borda da foto (ex.: animal sem as pernas), ele sangra para fora da página
    naquele lado, para não aparecer um corte reto no meio do post."""
    d, iw, ih, toca = _recorte(nome)
    alt = ih * w / iw
    if toca["baixo"] and y + alt < 1350:
        y = 1350 - alt + 20
    if not toca["baixo"]:
        y = 1350 - alt  # pés ou base apoiados no fim da página
    if toca["dir"]:
        x = max(x, 1080 - w + 20)
    if toca["esq"]:
        x = min(x, -20)
    return f'<img class=p src="data:image/png;base64,{d}" style="left:{x}px;top:{y}px;width:{w}px">'


def _rc_capa(ft, titulo, sub="", destaque=None, recorte="vaca-holandesa", recorte_x=None, recorte_y=440, recorte_w=None,
             numero=None, brinco_xy=None, fim=False, **_):
    """Fundo verde liso. O recorte passa na frente da palavra principal, sem esconder a leitura."""
    resto, dest = _divide(titulo, destaque)
    numero = _numero(titulo) if numero is None else numero
    h = ""
    if resto:
        h += enc(56, 150, 968, 150, resto, css=f"font-weight:700;color:{CR}", maxpx=64, minpx=40, linhas=2, lh=1.12)
    h += enc(56, 300 if resto else 170, 968, 210 if resto else 300, dest.upper(), css=f"font-weight:800;color:{CR}", maxpx=260, minpx=70,
             linhas=1 if resto else 2, lh=1.0)
    animal = bool(recorte) and re.search(r"vaca|boi|gado|nelore|touro|bezerro", recorte, re.I)
    if fim:  # fecho: recorte menor no canto, texto acima
        recorte_w = recorte_w or 560; recorte_x = 1080 - recorte_w + 20 if recorte_x is None else recorte_x
    else:
        recorte_w = recorte_w or (1080 if animal else 560)
        recorte_x = (40 if animal else 1080 - recorte_w - 20) if recorte_x is None else recorte_x
    if recorte:
        h += _img_recorte(recorte, recorte_x, recorte_y if not fim else 700, recorte_w)
    if numero and not fim:
        # no animal, o brinco vai na orelha (62% da largura, 26% da altura do recorte, como na amostra aprovada)
        _, iw, ih, _t = _recorte(recorte) if recorte else (0, 1, 1, 0)
        bx, by = brinco_xy or ((recorte_x + .62 * recorte_w, recorte_y + .26 * ih * recorte_w / iw) if animal else (170, 760))
        h += _brinco(bx, by, 1.25, numero)
    if sub and not fim and not animal:
        h += cx(56, 900, 1080 - recorte_w - 120, 330, esc(sub), f"font-size:40px;line-height:1.32;color:{CR}", 34)
    return f'<div class=s style="background:{VM}">{h}{logo("verde", 56, 56)}</div>'


def _rc_interno(n, total, titulo, texto, ft=None, recorte=None, recorte_w=560, **_):
    """Fundo creme. Palavra-título na largura da página; o recorte à direita, o texto à esquerda."""
    h = enc(56, 150, 968, 380, titulo.upper(), css=f"font-weight:800;color:{VM}", maxpx=200, minpx=64, linhas=4, lh=1.02)
    if recorte:
        h += _img_recorte(recorte, 1080 - recorte_w - 20, 560, recorte_w)
        h += _brinco(150, 660, 1.05, n, -6)
        h += cx(56, 800, 400, 460, texto, f"font-size:40px;line-height:1.32;color:{VE}", 34)
    else:
        h += _brinco(150, 660, 1.05, n, -6)
        h += cx(56, 800, 968, 440, texto, f"font-size:48px;line-height:1.32;color:{VE}", 38)
    return f'<div class="s claro" style="background:{CR}">{h}{logo("claro", 56, 56, 84, simbolo=True)}<div class=p style="right:56px;top:66px;font:600 28px I;color:{VM}">{n + 1}/{total}</div></div>'


# ================================================================== 3. TALÃO DE PEDIDO
def _talao(miolo):
    furos = "".join(f'<circle cx={60 + i * 48} cy=46 r=11 fill="{VE}"/>' for i in range(21))
    return (f'<div class="s claro" style="background:{VE}"><div class=p style="left:34px;top:26px;width:1026px;height:1306px;background:{Y}"></div>'
            f'<div class=p style="left:20px;top:0;width:1026px;height:1312px;background:{CR}"></div>'
            f'<svg width=1080 height=1350>{furos}<line x1=20 x2=1046 y1=88 y2=88 stroke="{VM}" stroke-width=3 stroke-dasharray="14 10"/></svg>{miolo}</div>')


def _visto(x, y, s=1):
    return f'<path transform="translate({x},{y}) scale({s})" d="M-24,2 Q-12,14 -6,26 Q6,-14 34,-34" fill="none" stroke="{VM}" stroke-width=9 stroke-linecap=round stroke-linejoin=round />'


ROT = f"font-size:30px;font-weight:600;color:{VM}"


def _tl_capa(ft, titulo, sub="", itens=(), rotulo="Pedido", colunas=("Nº", "Item", "Viu?"), preenchidos=None, rodape=None, fim=False, **_):
    """Folha de talão com a tabela dos itens. As últimas linhas ficam em branco, para dar motivo de arrastar."""
    h = logo("claro", 70, 130, 330) + f'<div class="p u" style="left:600px;top:128px;width:396px;font-weight:700;font-size:36px;color:{VM};text-align:right">{esc(rotulo)}</div>'
    if fim:
        h += enc(70, 300, 926, 520, titulo, css=f"font-weight:700;color:{VE}", maxpx=92, minpx=52, linhas=5, lh=1.12)
        h += f'<svg width=1080 height=1350>{_visto(540, 1000, 3)}</svg>'
        h += f'<div class=p style="left:70px;top:1160px;width:926px;{ROT};text-align:center">Visto do vendedor</div>'
        return _talao(h)
    itens = list(itens)[:6] or ["", "", ""]
    num = _numero(titulo)  # "5 sinais..." com 3 itens no post: 5 linhas, 3 preenchidas
    nl = max(len(itens), 3, min(6, int(num)) if num else 0)
    preenchidos = (len(itens) if nl > len(itens) else max(1, len(itens) - 2)) if preenchidos is None else preenchidos
    h += enc(70, 228, 926, 300, titulo, css=f"font-weight:700;color:{VE}", maxpx=76, minpx=46, linhas=4, lh=1.1)
    y0, rh = 660, min(140, 500 // nl)
    L = lambda x1, y1, x2, y2: f'<line x1={x1} y1={y1} x2={x2} y2={y2} stroke="{VM}" stroke-width=3 />'
    lin = "".join(L(70, y0 + i * rh, 996, y0 + i * rh) for i in range(nl + 1)) + L(170, y0 - 54, 170, y0 + nl * rh) + L(866, y0 - 54, 866, y0 + nl * rh)
    lin += L(70, y0 - 54, 996, y0 - 54) + L(70, y0 - 54, 70, y0 + nl * rh) + L(996, y0 - 54, 996, y0 + nl * rh)
    lin += "".join(_visto(928, y0 + i * rh + rh // 2) for i in range(preenchidos))
    h += (f'<div class=p style="left:94px;top:{y0 - 46}px;{ROT}">{colunas[0]}</div><div class=p style="left:196px;top:{y0 - 46}px;{ROT}">{esc(colunas[1])}</div>'
          f'<div class=p style="left:880px;top:{y0 - 46}px;width:110px;{ROT}">{colunas[2]}</div>')
    for i in range(nl):
        h += f'<div class="p u" style="left:104px;top:{y0 + i * rh + rh // 2 - 22}px;font-weight:700;font-size:36px;color:{VE}">{i + 1}</div>'
        if i < preenchidos and i < len(itens):
            h += enc(200, y0 + i * rh + 6, 650, rh - 10, itens[i], cls="", css=f"font-family:Mao;font-weight:700;color:{K}", maxpx=58, minpx=30, linhas=2, lh=1.05)
    falta = nl - preenchidos
    rod = rodape if rodape is not None else (f"Faltam {falta}. Arraste para completar." if falta else (sub or "Arraste para ver cada um."))
    h += cx(70, y0 + nl * rh + 40, 926, 80, esc(rod), f"font-size:32px;font-weight:600;color:{VE}", 28)
    return _talao(h + f"<svg width=1080 height=1350>{lin}</svg>")


def _tl_interno(n, total, titulo, texto, ft=None, acao=None, rotulo="Pedido", rotulos=("Item", "O que acontece", "O que fazer"), **_):
    """Uma linha do pedido aberta em campos: o item à mão, o que acontece e o que fazer, com o visto."""
    campos = [(rotulos[0], None)] + ([(rotulos[1], texto)] if re.sub(r"<[^>]+>", "", texto or "").strip() else []) + ([(rotulos[2], acao)] if acao else [])
    h = logo("claro", 70, 128, 84, simbolo=True) + f'<div class="p u" style="left:400px;top:128px;width:596px;font-weight:700;font-size:36px;color:{VM};text-align:right">{esc(rotulo)}, linha {n}</div>'
    topo, fim = 216, 1054
    alturas = [300] + [[], [520], [300, 238]][len(campos) - 1] if len(campos) > 1 else [1]
    alturas = [a * (fim - topo) / sum(alturas) for a in alturas]
    y = topo; box = ""
    for (rot, txt), a in zip(campos, alturas):
        a = int(a)
        box += f'<div class=p style="left:70px;top:{y}px;width:926px;height:{a}px;border:3px solid {VM}"></div><div class=p style="left:94px;top:{y + 20}px;{ROT}">{esc(rot)}</div>'
        if txt is None:
            box += enc(94, y + 70, 870, a - 90, titulo, cls="", css=f"font-family:Mao;font-weight:700;color:{K}", maxpx=124, minpx=56, linhas=2, lh=1.2)
        else:
            peso = 700 if rot == rotulos[2] else 500
            box += cx(94, y + 70, 870, a - 90, txt, f"font-size:46px;line-height:1.34;font-weight:{peso};color:{VE}", 36)
        y += a
    box += f'<div class=p style="left:70px;top:{fim}px;width:926px;height:188px;border:3px solid {VM}"></div><div class=p style="left:94px;top:{fim + 20}px;{ROT}">Visto do vendedor</div>'
    box += f'<svg width=1080 height=1350>{_visto(520, fim + 106, 2.3)}</svg>'
    return _talao(h + box)


# ================================================================== 4. SACA
def _saca(cor, linha, tinta_esc, miolo, fora=""):
    return (f'<div class="s{" claro" if cor == CR else ""}" style="background:{cor}">'
            f'<div class=p style="inset:0;background:repeating-linear-gradient(90deg,{linha}38 0 2px,transparent 2px 7px),repeating-linear-gradient(0deg,{linha}26 0 2px,transparent 2px 7px),{cor}"></div>'
            f'<svg width=0 height=0><filter id=gasto x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".05 .09" numOctaves=3 seed=7 result=n /><feColorMatrix in=n values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -16 11.9" result=m /><feComposite in=SourceGraphic in2=m operator=in /></filter>'
            f'<filter id=pano x=0 y=0 width="100%" height="100%"><feTurbulence type=fractalNoise baseFrequency=".0022 .0045" numOctaves=2 seed=11 /><feGaussianBlur stdDeviation=9 /><feDiffuseLighting surfaceScale=60 lighting-color="#fff" diffuseConstant=1.22><feDistantLight azimuth=215 elevation=58 /></feDiffuseLighting></filter></svg>'
            f'<div class=p style="inset:0;filter:url(#gasto)">{miolo}</div>'
            f'<svg width=1080 height=1350 style="mix-blend-mode:multiply;opacity:.62"><rect x=-80 y=-80 width=1240 height=1510 filter="url(#pano)"/></svg>'
            f'<svg width=1080 height=1350><rect x=0 y=0 width=1080 height=74 fill="{K}" fill-opacity=.12 /><line x1=0 x2=1080 y1=40 y2=40 stroke="{tinta_esc}" stroke-width=9 stroke-dasharray="34 16"/><line x1=0 x2=1080 y1=58 y2=58 stroke="{tinta_esc}" stroke-width=5 stroke-dasharray="10 40"/></svg>'
            f'{fora}</div>')


def _sc_capa(ft, titulo, sub="", destaque=None, chamada=None, tag="", fim=False, **_):
    """Saca creme com a palavra principal carimbada na faixa verde. Pede título curto."""
    resto, dest = _divide(titulo, destaque)
    m = re.match(r"(\d+\s+\S+)\s+(.*)", resto)
    miolo = ""
    if m and not fim:  # "5 sinais" grande, o resto menor
        miolo += enc(64, 124, 952, 200, m.group(1), cls="st", css=f"color:{VM}", maxpx=230, minpx=90, linhas=1, lh=.86, lfix=True)
        miolo += enc(64, 338, 952, 190, m.group(2), cls="st", css=f"color:{VE}", maxpx=110, minpx=56, linhas=2, lh=.9, lfix=True)
    elif resto:
        miolo += enc(64, 124, 952, 400, resto, cls="st", css=f"color:{VE}", maxpx=200, minpx=60, linhas=3, lh=.88, lfix=True)
    miolo += f'<div class=p style="left:0;top:560px;width:1080px;height:440px;background:{VM}"></div>'
    miolo += enc(64, 610, 952, 340, dest, cls="st", css=f"color:{CR}", maxpx=330, minpx=90, linhas=2, lh=.86, lfix=True)
    ch = chamada if chamada is not None else (f"Conteúdo:<br>{esc(tag)}" if tag else "")
    fora = (f'<div class=p style="left:64px;top:1090px;width:952px;border-top:6px solid {VE}"></div>' + logo("claro", 64, 1170, 460)
            + (cx(620, 1150, 396, 120, ch, f"font-weight:700;font-size:34px;line-height:1.3;color:{VE};text-align:right", 28) if ch else ""))
    return _saca(CR, VE, VM, miolo, fora)


def _sc_interno(n, total, titulo, texto, ft=None, **_):
    """Saca verde com o título carimbado e a explicação na etiqueta costurada, sem desgaste."""
    vazio = not re.sub(r"<[^>]+>", "", texto or "").strip()
    if vazio:  # sem explicação: só o número e o título carimbados
        miolo = (enc(64, 130, 400, 300, str(n), cls="st", css=f"color:{Y}", maxpx=300, minpx=120, linhas=1, lh=1)
                 + enc(64, 470, 952, 760, titulo, cls="st", css=f"color:{CR}", maxpx=260, minpx=80, linhas=4, lh=.9, lfix=True))
        return _saca(VM, K, Y, miolo)
    miolo = enc(64, 130, 952, 640, titulo, cls="st", css=f"color:{CR}", maxpx=280, minpx=80, linhas=3, lh=.9, lfix=True)
    fora = (f'<div class=p style="left:64px;top:850px;width:952px;height:420px;background:{CR};box-shadow:0 10px 22px #0E1A1266"></div>'
            f'<svg width=1080 height=1350><rect x=80 y=866 width=920 height=388 fill=none stroke="{VM}" stroke-width=5 stroke-dasharray="20 12"/></svg>'
            + enc(104, 900, 200, 330, str(n), cls="st", css=f"color:{VM}", maxpx=330, minpx=120, linhas=1, lh=1)
            + cx(320, 906, 650, 330, texto, f"font-size:42px;line-height:1.32;color:{VE}", 34))
    return _saca(VM, K, Y, miolo, fora)


# ================================================================== 5. SILOS (infográfico)
def _br(v):
    s = f"{v:,.0f}" if float(v).is_integer() else f"{v:,.1f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def silos(titulo, itens, fonte, sub="", cta="Salve e envie para alguém.", destaque=None, fundo="escuro", formato=_br, ordenar=True,
          prefixo="", sufixo="", **_):
    """Cada silo é um item. A altura do corpo é proporcional ao valor (base no zero); o telhado tem tamanho fixo.
    destaque: rótulo do item em amarelo (padrão: o maior). Até 7 itens. fonte é obrigatória."""
    if not fonte:
        raise ValueError("silos: informe a fonte dos dados")
    itens = list(itens)
    if not 2 <= len(itens) <= 7:
        raise ValueError("silos: use de 2 a 7 itens")
    if ordenar:
        itens.sort(key=lambda x: -x[1])
    destaque = destaque or max(itens, key=lambda x: x[1])[0]
    escuro = fundo == "escuro"
    bg, corpo, txt, chao, telhado = (VE, CR, CR, VM, VC) if escuro else (CR, VM, VE, VE, VC)
    base, teto = 1130, 590
    n = len(itens); slot = 952 / n; lw = min(150, slot * .8)
    mx = max(v for _, v in itens)
    g = f'<rect y={base} width=1080 height=230 fill="{chao}"/>'
    rot = ""
    for i, (r, v) in enumerate(itens):
        h = (base - teto) * v / mx if mx else 0
        x = 64 + i * slot + (slot - lw) / 2; y = base - h
        c = Y if r == destaque else corpo
        g += f'<path d="M{x:.0f},{y:.0f} L{x + lw / 2:.0f},{y - 34:.0f} L{x + lw:.0f},{y:.0f}Z" fill="{telhado}"/><rect x={x:.0f} y={y:.0f} width={lw:.0f} height={h:.0f} fill="{c}"/>'
        g += "".join(f'<rect x={x:.0f} y={yy} width={lw:.0f} height=4 fill="{K}" fill-opacity=.2 />' for yy in range(int(base - 26), int(y) + 6, -26))
        rot += enc(64 + i * slot + 4, y - 96, slot - 8, 46, f"{prefixo}{formato(v)}{sufixo}", cls="", css=f"font-family:I;font-weight:700;color:{txt};text-align:center", maxpx=40, minpx=28, linhas=1)
        rot += enc(64 + i * slot + 4, base + 24, slot - 8, 52, str(r), css=f"font-weight:700;color:{CR};text-align:center", maxpx=38, minpx=28, linhas=1)
    h = (f'<div class="s{"" if escuro else " claro"}" style="background:{bg}"><svg width=1080 height=1350>{g}</svg>{rot}' + logo("escuro" if escuro else "claro", 64, 64)
         + enc(64, 146, 952, 190 if sub else 300, titulo, css=f"font-weight:700;color:{txt}", maxpx=70, minpx=44, linhas=4, lh=1.1)
         + (cx(64, 350, 700, 100, esc(sub), f"font-size:36px;line-height:1.3;color:{txt}", 28) if sub else "")
         + cx(64, 1212, 952, 46, esc(cta), f"font-size:34px;font-weight:700;color:{CR}", 28)
         + cx(64, 1258, 952, 72, f"Fonte: {esc(fonte)}.", f"font-size:28px;line-height:1.25;color:{CR}", 28) + "</div>")
    return [h]


# ================================================================== 6. PLACAS DE CAMPO (infográfico)
def _layout_placas(k, textos=None):
    """Placas em zigue-zague, crescendo de cima para baixo; a última ocupa a largura útil.
    Devolve [(x, y, largura, altura, corpo do nome, corpo da linha, haste)]."""
    topo, chao = 330, 1214
    alts = []
    for i in range(k):  # a placa cresce se a linha precisar de duas linhas
        t = i / (k - 1); w = 952 if i == k - 1 else 560 + 300 * t; fs, fl = 38 + 42 * t, 32 + 8 * t
        n = math.ceil(len(textos[i]) * fl * .53 / (w * .88)) if textos else 1
        alts.append(max(124 + 80 * t, fs * 1.25 + n * fl * 1.18 + 40))
    if sum(alts) + 14 * (k - 1) > chao - topo:  # texto longo: as placas encolhem por igual para caber
        f = (chao - topo - 14 * (k - 1)) / sum(alts); alts = [a * f for a in alts]
    gap = (chao - topo - sum(alts)) / (k - 1)
    out, y = [], topo
    for i, hh in enumerate(alts):
        t = i / (k - 1); ult = i == k - 1
        w = 952 if ult else 560 + 300 * t
        x = 64 if ult else (1016 - w if (k - 1 - i) % 2 else 64)
        out.append((round(x), round(y), round(w), round(hh), round(38 + 42 * t), round(32 + 8 * t), round(gap + 30)))
        y += hh + gap
    return out


def placas(titulo, etapas, ft="soja-lavoura", foco=(.5, .78), sub="", cta="Onde o seu trava? Salve.", **_):
    """Foto de lavoura com céu livre para o título. Uma placa por etapa (3 a 5), em zigue-zague, crescendo
    para a frente; a última é amarela e a maior. etapas = [(nome, linha curta), ...]."""
    etapas = list(etapas)
    if not 3 <= len(etapas) <= 5:
        raise ValueError("placas: use de 3 a 5 etapas")
    pos = _layout_placas(len(etapas), [e[1] for e in etapas])
    ceu = (0, 0, 1080, 300)
    escura = not clara(ft, ceu, foco)
    tc = CR if escura else K
    a = escurecer_para(ft, ceu, foco, alvo=4.5) if escura else 0
    h = f'<div class="s{"" if escura else " claro"}" style="{foto_css(ft, foco)}">'
    if a > .05:
        h += f'<div class=p style="left:0;right:0;top:0;height:340px;background:linear-gradient(rgba(14,26,18,{a:.2f}) 70%,rgba(14,26,18,0))"></div>'
    h += enc(64, 56, 952, 120 if sub else 230, titulo, css=f"font-weight:700;color:{tc}", maxpx=92, minpx=52, linhas=2 if sub else 3, lh=1.06)
    if sub:
        h += cx(64, 186, 952, 110, esc(sub), f"font-size:40px;line-height:1.3;font-weight:600;color:{tc}", 30)
    for i, ((nome, linha), (x, y, w, hh, fs, fl, haste)) in enumerate(zip(etapas, pos)):
        ult = i == len(etapas) - 1
        bg, fg = (Y, K) if ult else (CR, VE)
        s = max(8, w * .022)
        haste = 1232 - (y + hh) if ult else haste
        h += (f'<div class=p style="left:{x + w * .2 - s / 2}px;top:{y + hh - 4}px;width:{s}px;height:{haste}px;background:{CR}"></div>'
              f'<div class=p style="left:{x + w * .8 - s / 2}px;top:{y + hh - 4}px;width:{s}px;height:{haste}px;background:{CR}"></div>'
              f'<div class=p style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:{bg};box-shadow:0 {hh * .05:.0f}px {hh * .12:.0f}px #0E1A1280"></div>')
        pad = w * .06
        h += enc(x + pad, y + hh * .12, w - 2 * pad, fs * 1.2, f"{i + 1}. {nome}", css=f"font-weight:700;color:{fg}", maxpx=fs, minpx=30, linhas=1, lh=1.15)
        h += cx(x + pad, y + hh * .12 + fs * 1.25, w - 2 * pad, hh * .88 - fs * 1.25 - 6, esc(linha), f"font-size:{fl}px;line-height:1.18;color:{fg}", 30)
    h += f'<div class=p style="left:0;top:1232px;width:1080px;height:118px;background:{VE}"></div>' + logo("escuro", 64, 1270)
    h += cx(420, 1266, 596, 50, esc(cta), f"font-size:34px;font-weight:600;color:{CR};text-align:right", 28) + "</div>"
    return [h]


# ================================================================== montagem de carrossel
_CAPA = {"foto_limpa": _fl_capa, "recorte": _rc_capa, "talao": _tl_capa, "saca": _sc_capa}
_INT = {"foto_limpa": _fl_interno, "recorte": _rc_interno, "talao": _tl_interno, "saca": _sc_interno}


def _tx(t):
    return esc(t).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def carrossel(estilo, titulo, itens, fotos=None, tag="", sub="", destaque=None, cta=None, recorte=None, recortes=None, **op):
    """Monta um carrossel inteiro: capa + um slide por item + fecho (se houver cta).
    itens: [(título, texto)] ou [(título, texto, o que fazer)]. O número de slides vem da lista.
    fotos: lista de nomes em assets/fotos (repete em ciclo). recortes: PNGs em gerador/assets/recortes."""
    if estilo not in _CAPA:
        raise ValueError(f"estilo de carrossel desconhecido: {estilo}. Use: {', '.join(CARROSSEL)}")
    itens = [tuple(i) for i in itens]
    total = 1 + len(itens) + (1 if cta else 0)
    if total > MAX_SLIDES:
        raise ValueError(f"{total} slides: o Instagram aceita até {MAX_SLIDES}")
    fotos = list(fotos or ["soja-lavoura"])
    f = lambda i: fotos[i % len(fotos)]
    rc = lambda i: (recortes[i % len(recortes)] if recortes else None)
    foco1 = op.pop("foco", (.5, .5)); focos = op.pop("focos", None) or [foco1]
    fo = lambda i: tuple(focos[i % len(focos)])
    capa_kw = dict(op)
    if estilo == "recorte":
        capa_kw["recorte"] = op["recorte"] = recorte or capa_kw.get("recorte", "vaca-holandesa")
    out = [_CAPA[estilo](f(0), titulo, sub=sub, destaque=destaque, tag=tag, itens=[i[0] for i in itens], foco=fo(0), **capa_kw)]
    for k, it in enumerate(itens, 1):
        t, x = it[0], _tx(it[1])
        acao = _tx(it[2]) if len(it) > 2 else None
        kw = {kk: v for kk, v in op.items() if kk in ("rotulo", "rotulos")}
        if "recortes_w" in op:
            kw["recorte_w"] = op["recortes_w"]
        if acao and estilo != "talao":
            x = f"{x}<b style='display:block;margin-top:22px'>{acao}</b>"
        out.append(_INT[estilo](k, total, t, x, f(k), foco=fo(k), recorte=rc(k - 1), acao=acao, **kw))
    if cta:
        out.append(_fecho(estilo, cta, f(len(itens) + 1), fo(len(itens) + 1), tag, op))
    return out


def _fecho(estilo, cta, ft, foco, tag, op):
    if estilo == "foto_limpa":
        return _fl_capa(ft, cta, foco=foco, fim=True)
    if estilo == "recorte":
        return _rc_capa(ft, cta, destaque=op.get("destaque_fecho"), recorte=op.get("recorte_fecho", op.get("recorte")), fim=True)
    if estilo == "talao":
        return _tl_capa(ft, cta, rotulo=op.get("rotulo", "Pedido"), fim=True)
    return _sc_capa(ft, cta, tag="", chamada="", fim=True)


def capa(estilo, ft, titulo, sub="", tag="", **op):
    """Só a capa (mesma assinatura de capas_rodizio.capa)."""
    return _CAPA[estilo](ft, titulo, sub=sub, tag=tag, **op)


def infografico(estilo, **dados):
    return {"silos": silos, "placas": placas}[estilo](**dados)


def gerar(spec):
    """spec (dict/JSON): {"estilo": ..., e os parâmetros do estilo}. Devolve a lista de slides em HTML."""
    spec = dict(spec); e = spec.pop("estilo"); spec.pop("nome", None)
    for k in ("foco", "brinco_xy"):
        if k in spec:
            spec[k] = tuple(spec[k])
    if "focos" in spec:
        spec["focos"] = [tuple(f) for f in spec["focos"]]
    if e in INFOGRAFICO:
        if "itens" in spec:
            spec["itens"] = [tuple(i) for i in spec["itens"]]
        if "etapas" in spec:
            spec["etapas"] = [tuple(i) for i in spec["etapas"]]
        return infografico(e, **spec)
    return carrossel(e, **spec)


# ================================================================== checagem da marca no texto
PROIBIDO = [(r"\bcomente\b", 'CTA "comente" (use salve, envie para alguém ou siga)'), (r"—", "travessão"),
            (r"\bagr[oô]nomos?\b", 'escreva "profissionais", não "agrônomo"'), (r"\bveterin[aá]rios?\b", 'escreva "profissionais", não "veterinário"'),
            (r"vaga garantida|emprego garantido|sal[aá]rio garantido", "promessa de vaga ou salário")]


def checar_texto(spec):
    txt = json.dumps(spec, ensure_ascii=False)
    return [m for r, m in PROIBIDO if re.search(r, txt, re.I)]


# ================================================================== render e conferência
CHECA = r"""() => { const r = []; const s = document.querySelector('.s');
  const w = document.createTreeWalker(s, 4); const caixas = [];
  while (w.nextNode()) { const n = w.currentNode; if (!n.textContent.trim()) continue; const el = n.parentElement;
    if (el.closest('style')) continue; const g = document.createRange(); g.selectNodeContents(n); const c = g.getBoundingClientRect();
    const cs = getComputedStyle(el); const z = parseFloat(cs.fontSize) * (el.closest('svg') ? (el.closest('g')?.getCTM()?.a || 1) : 1);
    const cor = el.closest('svg') ? cs.fill : cs.color;
    if (c.width < 1) continue;
    if (c.left < 40 || c.right > 1040 || c.top < 20 || c.bottom > 1330) r.push(`fora da margem: "${n.textContent.trim().slice(0, 30)}" ${[c.left, c.top, c.right, c.bottom].map(Math.round)}`);
    if (z < 27.5) r.push(`texto menor que 28 px (${Math.round(z)}): "${n.textContent.trim().slice(0, 30)}"`);
    caixas.push({ t: n.textContent.trim().slice(0, 30), x: c.left, y: c.top, w: c.width, h: c.height, cor, z, peso: +cs.fontWeight }); }
  document.querySelectorAll('img').forEach(i => { if (!i.naturalWidth) r.push('imagem não carregou'); });
  return { erros: r, caixas }; }"""

CARREGA = "async () => { await Promise.all([...document.fonts].map(f => f.load())); await document.fonts.ready; }"

SEM_TEXTO = "*{color:transparent!important;text-shadow:none!important}svg text{fill:transparent!important}"


def _cor(s):
    m = re.findall(r"[\d.]+", s)
    return tuple(int(float(v)) for v in m[:3]) if m else (0, 0, 0)


def renderizar(slides, pasta, nome, jpg=True, checar=True):
    """Gera PNG (e JPG para o Instagram) de cada slide em `pasta`/<nome>_NN. Devolve {arquivo: [problemas]}."""
    from playwright.sync_api import sync_playwright
    pasta = pathlib.Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    rel = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for i, h in enumerate(slides, 1):
            pg.set_content(f"<!doctype html><meta charset=utf-8><style>{css_base()}</style>{h}")
            pg.evaluate(CARREGA); pg.wait_for_timeout(100)
            erros = pg.evaluate(FIT)
            arq = pasta / f"{nome}_{i:02d}.png"; pg.screenshot(path=str(arq))
            if checar:
                info = pg.evaluate(CHECA); erros += info["erros"]
                pg.add_style_tag(content=SEM_TEXTO); pg.wait_for_timeout(50)
                fundo = pasta / ".fundo.png"; pg.screenshot(path=str(fundo))
                bgim = Image.open(fundo).convert("RGB")
                for c in info["caixas"]:
                    caixa = (max(0, int(c["x"])), max(0, int(c["y"])), min(1080, int(c["x"] + c["w"])), min(1350, int(c["y"] + c["h"])))
                    if caixa[2] - caixa[0] < 2 or caixa[3] - caixa[1] < 2:
                        continue
                    L = bgim.crop(caixa).convert("L").histogram(); tot = sum(L)
                    corl = _cor(c["cor"]); claro_txt = _lum(corl) > .4
                    alvo_q = .9 if claro_txt else .1; acc = 0; q = 0
                    for v, nn in enumerate(L):
                        acc += nn
                        if acc >= tot * alvo_q:
                            q = v; break
                    ct = contraste(corl, (q, q, q))
                    grande = c["z"] >= 36 or (c["z"] >= 28 and c["peso"] >= 700)
                    if ct < (3 if grande else 4.5):
                        erros.append(f'contraste {ct:.1f}: "{c["t"]}"')
                fundo.unlink()
            if jpg:
                Image.open(arq).convert("RGB").save(arq.with_suffix(".jpg"), quality=90)
            rel[arq.name] = erros
        br.close()
    return rel


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    dados = json.loads(pathlib.Path(sys.argv[1]).read_text())
    for spec in (dados if isinstance(dados, list) else [dados]):
        avisos = checar_texto(spec)
        nome = spec.get("nome") or spec["estilo"]
        rel = renderizar(gerar(spec), sys.argv[2], nome)
        for arq, err in rel.items():
            print(arq, "ok" if not err and not avisos else "; ".join(avisos + err))
