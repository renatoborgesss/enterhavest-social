"""Prancha única com os 10 modelos numerados."""
import pathlib
from modelos import BASE, VE, CR, Y, K
H = pathlib.Path(__file__).resolve().parent
P = sorted((H.parent/"png").glob("[01]*.png"))
nomes = ["Foto limpa","Recorte","Coluna","Talão de pedido","Talhões","Porteira","Saca","Silos","Placas de campo","Divisa"]
cel = ""
for n in range(1, 11):
    fs = [f for f in P if f.name.startswith(f"{n:02d}")]
    cel += f'<div class=c style="grid-column:span {len(fs)}"><h2><b>{n}</b>{nomes[n-1]}</h2><div class=r>{"".join(f"<img src=../../png/{f.name}>" for f in fs)}</div></div>'
(H/"html/prancha.html").write_text(f"""<!doctype html><meta charset=utf-8><style>{BASE}
body{{width:2700px;height:auto;overflow:visible;background:#fff;font-family:I}}
.g{{display:grid;grid-template-columns:repeat(6,1fr);gap:56px 32px;padding:56px}}.c.last{{}}
h2{{white-space:nowrap;font:700 32px/1 U;color:{VE};display:flex;align-items:center;gap:16px;margin-bottom:18px;letter-spacing:-.02em}}h2 b{{background:{Y};color:{K};min-width:64px;height:64px;display:flex;align-items:center;justify-content:center;padding:0 12px}}
.r{{display:flex;gap:14px}}.r img{{flex:1;min-width:0;width:100%;display:block;outline:2px solid #1F2B2222}}</style><div class=g>{cel}</div>""")
