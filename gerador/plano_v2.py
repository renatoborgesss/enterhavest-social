"""Monta o calendário v2 (06/12/2026 a 04/01/2027): 9h educativo, 12h opinião, 18h Enter Harvest/dados/formatos."""
import json, pathlib, sys
from datetime import date, timedelta
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import mes, conteudo_v2
from week1 import HT

cal = {p["slug"]: p for p in json.loads((ROOT / "posts/calendario.json").read_text())}
v2 = {}
for pil, slug, kind, data, cap in conteudo_v2.POSTS:
    k, slides = mes.build(pil, kind, data)
    v2[slug] = {"slug": f"m2-{slug}", "pilar": mes.NOME.get(pil, "Humor"),
                "images": [f"m2-{slug}_{i:02d}.jpg" for i in range(1, len(slides) + 1)], "caption": cap + "\n\n" + HT}

def espalhar(grupos):
    seq = []
    for gi, lst in enumerate(grupos):
        for i, p in enumerate(lst): seq.append(((i + 0.5) / len(lst), gi, p))
    return [p for *_, p in sorted(seq, key=lambda x: (x[0], x[1]))]

P = conteudo_v2.POSTS
op = [v2[p[1]] for p in P if p[0] == "op"]
eh = [v2[p[1]] for p in P if p[0] == "eh" and p[1] not in ("natal-v2", "ano-novo-v2")]
dados = [v2[p[1]] for p in P if p[0] == "dados"] + [cal["09-12_infografico-uf"], cal["11-12_infografico-safra"]]
form = [v2[p[1]] for p in P if p[0] in ("emp", "carr", "prosp", "soft", "neg")]
hum = [v2[p[1]] for p in P if p[0] == "hum"]
tarde = espalhar([eh, dados, form, hum])
edu = ["08-12_rtv", "m-ancoragem", "10-12_cliente-ideal", "11-12_escuta", "m-primeira-visita", "10-12_quiz-objecao",
       "m-soft-skills-comercial", "m-fontes-lista", "11-12_postura", "m-perguntas-negociacao", "12-12_infografico-prospeccao",
       "m-semana-rtv", "10-12_esta-caro", "m-ligacao-fria", "m-falar-produtor", "m-fases-negociacao", "13-12_recem-formado",
       "m-pedir-indicacao", "m-desconto-troca", "m-perguntas-abertas", "12-12_infografico-objecoes", "m-funil-rtv",
       "m-objecao-socio", "m-follow-up", "m-silencio", "m-primeiro-whatsapp", "m-alternativa", "m-concorrente-barato",
       "m-sinais-compra", "m-pedir-pedido"]
manha = [cal[s] for s in edu]
assert len(op) == 28 and len(tarde) == 30 and len(manha) == 30, (len(op), len(tarde), len(manha))

novo = [cal["07-12_enter-harvest"]]  # já publicado em 05/12
for d in range(30):
    dia = (date(2026, 12, 6) + timedelta(d)).isoformat()
    meio = v2["natal-v2"] if dia == "2026-12-25" else v2["ano-novo-v2"] if dia == "2027-01-01" else op.pop(0)
    for h, post in (("09:00", manha.pop(0)), ("12:00", meio), ("18:00", tarde.pop(0))):
        novo.append({**{k: v for k, v in post.items() if k not in ("date", "time")}, "date": dia, "time": h})
assert not op
(ROOT / "posts/calendario.json").write_text(json.dumps(novo, ensure_ascii=False, indent=2))
print(len(novo), "posts no calendário;", len(v2), "novos")
