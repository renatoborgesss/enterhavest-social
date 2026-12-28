"""Uma imagem por modelo, numerada de 01 a 10 (capa e interno juntos), para aprovar ou reprovar."""
import pathlib
from modelos import BASE, VE, Y, K
H = pathlib.Path(__file__).resolve().parent
nomes = ["Foto limpa","Recorte","Coluna","Talão de pedido","Talhões","Porteira","Saca","Silos","Placas de campo","Divisa"]
for n, nome in enumerate(nomes, 1):
    fs = sorted((H.parent/"png").glob(f"{n:02d}-*.png"))
    leg = ["Capa", "Slide interno"] if len(fs) == 2 else ["Infográfico inteiro"]
    figs = "".join(f'<div><img src="../../png/{f.name}"><p>{l}</p></div>' for f, l in zip(fs, leg))
    (H/f"html/n{n:02d}.html").write_text(f"""<!doctype html><meta charset=utf-8><style>{BASE}
body{{width:max-content;height:auto;overflow:visible;background:#fff;font-family:I;padding:48px}}
h1{{font:700 64px/1 U;color:{VE};display:flex;align-items:center;gap:32px;margin-bottom:36px;white-space:nowrap}}h1 b{{background:{Y};color:{K};min-width:130px;height:130px;padding:0 20px;display:flex;align-items:center;justify-content:center;font-size:84px}}
.r{{display:flex;gap:32px}}img{{width:1080px;display:block;outline:2px solid #1F2B2233}}p{{font-size:40px;font-weight:600;color:{VE};margin-top:18px}}</style><h1><b>{n}</b>{nome}</h1><div class=r>{figs}</div>""")
