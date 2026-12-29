"""Integração com o Notion (plano gratuito): o banco "Posts" é a fonte da verdade do calendário.

Uso:
  python scripts/notion.py criar        # cria o banco dentro da página NOTION_PAGE_ID e salva notion.json
  python scripts/notion.py sincronizar  # envia ao Notion os posts de posts/calendario.json que ainda não estão lá
Precisa de NOTION_TOKEN (secret). Imagens continuam no GitHub (PUBLIC_BASE_URL).
"""
import json, os, pathlib, re, sys, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = ROOT / "notion.json"
API = "https://api.notion.com/v1"
TZ = "-03:00"
STATUS = ["Rascunho", "Aprovado", "Publicado"]
TEMAS = {"07-12_enter-harvest": "Enter Harvest", "08-12_rtv": "Carreira", "09-12_infografico-uf": "Dados",
         "10-12_quiz-objecao": "Negociação", "11-12_postura": "Soft skills", "12-12_infografico-objecoes": "Negociação",
         "10-12_cliente-ideal": "Prospecção", "10-12_esta-caro": "Negociação", "11-12_infografico-safra": "Dados",
         "11-12_escuta": "Soft skills", "12-12_infografico-prospeccao": "Prospecção", "13-12_humor-cha-de-cadeira": "Humor",
         "13-12_recem-formado": "Carreira", "13-12_humor-vou-pensar": "Humor"}


def req(method, path, body=None):
    h = {"Authorization": f"Bearer {os.environ['NOTION_TOKEN']}", "Notion-Version": "2022-06-28",
         "Content-Type": "application/json"}
    r = urllib.request.Request(f"{API}/{path}", data=json.dumps(body).encode() if body is not None else None,
                               headers=h, method=method)
    for tentativa in range(4):
        try:
            with urllib.request.urlopen(r, timeout=60) as resp:
                time.sleep(0.35)  # limite do Notion: ~3 chamadas por segundo
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 429 and tentativa < 3:
                time.sleep(2 + tentativa * 2)
                continue
            raise SystemExit(f"Erro Notion ({e.code}) em {path}: {e.read().decode()}")


def txt(s):
    s = s or ""
    return [{"type": "text", "text": {"content": s[i:i + 1900]}} for i in range(0, len(s), 1900)] or []


def ler_txt(prop):
    return "".join(t["plain_text"] for t in prop.get("rich_text", prop.get("title", [])))


def db_id():
    return json.loads(CFG.read_text())["database_id"] if CFG.exists() else os.getenv("NOTION_DB_ID")


def ativo():
    return bool(os.getenv("NOTION_TOKEN") and db_id())


def separar(caption):
    """Legenda e hashtags: as hashtags são o último parágrafo que só tem #."""
    partes = caption.rstrip().split("\n\n")
    if partes and all(w.startswith("#") for w in partes[-1].split()):
        return "\n\n".join(partes[:-1]), partes[-1]
    return caption, ""


def formato(post):
    n = len(post["images"])
    return "Infográfico" if n == 1 else "Carrossel"


def titulo(post):
    leg = separar(post["caption"])[0].split("\n")[0]
    leg = re.split(r"(?<=[.?!])\s", leg)[0]
    return (leg[:90] + "…") if len(leg) > 90 else leg


def criar():
    page = os.environ["NOTION_PAGE_ID"].replace("-", "")[-32:]
    sel = lambda nomes, cores: {"select": {"options": [{"name": n, "color": c} for n, c in zip(nomes, cores)]}}
    db = req("POST", "databases", {
        "parent": {"type": "page_id", "page_id": page},
        "title": txt("Posts Enter Harvest"),
        "is_inline": True,
        "properties": {
            "Post": {"title": {}},
            "Data": {"date": {}},
            "Status": sel(STATUS, ["gray", "yellow", "green"]),
            "Legenda": {"rich_text": {}},
            "Hashtags": {"rich_text": {}},
            "Tema": sel(["Negociação", "Soft skills", "Prospecção", "Carreira", "Dados", "Para empresas", "Enter Harvest", "Humor"],
                        ["green", "blue", "orange", "purple", "pink", "brown", "yellow", "red"]),
            "Formato": sel(["Carrossel", "Infográfico"], ["green", "blue"]),
            "Slides": {"number": {}},
            "Imagens": {"rich_text": {}},
            "Slug": {"rich_text": {}},
            "Instagram ID": {"rich_text": {}},
            "Facebook ID": {"rich_text": {}},
        }})
    CFG.write_text(json.dumps({"database_id": db["id"]}, indent=1))
    print("Banco criado:", db["id"], db.get("url"))


def paginas():
    out, cursor = [], None
    while True:
        body = {"page_size": 100, **({"start_cursor": cursor} if cursor else {})}
        r = req("POST", f"databases/{db_id()}/query", body)
        out += r["results"]
        if not r.get("has_more"):
            return out
        cursor = r["next_cursor"]


def sincronizar():
    base = os.environ["PUBLIC_BASE_URL"].rstrip("/")
    publicados = set()
    for f in (ROOT / "publicados").glob("*.json"):
        try:
            publicados.add(json.loads(f.read_text())["slug"])
        except Exception:
            pass
    existentes = {ler_txt(p["properties"]["Slug"]) for p in paginas()}
    cal = json.loads((ROOT / "posts/calendario.json").read_text())
    novos = 0
    for post in cal:
        if post["slug"] in existentes:
            continue
        leg, tags = separar(post["caption"])
        status = "Publicado" if post["slug"] in publicados else post.get("status", "Aprovado")
        props = {
            "Post": {"title": txt(titulo(post))},
            "Data": {"date": {"start": f"{post['date']}T{post.get('time', '18:00')}:00{TZ}"}},
            "Status": {"select": {"name": status}},
            "Legenda": {"rich_text": txt(leg)},
            "Hashtags": {"rich_text": txt(tags)},
            "Formato": {"select": {"name": formato(post)}},
            "Slides": {"number": len(post["images"])},
            "Imagens": {"rich_text": txt(", ".join(post["images"]))},
            "Slug": {"rich_text": txt(post["slug"])},
        }
        tema = post.get("pilar") or TEMAS.get(post["slug"])
        if tema:
            props["Tema"] = {"select": {"name": tema}}
        filhos = [{"object": "block", "type": "image", "image": {"type": "external", "external": {"url": f"{base}/{i}"}}}
                  for i in post["images"]]
        req("POST", "pages", {"parent": {"database_id": db_id()},
                              "cover": {"type": "external", "external": {"url": f"{base}/{post['images'][0]}"}},
                              "properties": props, "children": filhos})
        novos += 1
    print(f"{novos} post(s) enviados ao Notion.")


def calendario():
    """Posts com status Aprovado, no formato do calendario.json, lidos do Notion."""
    out = []
    for p in paginas():
        pr = p["properties"]
        if (pr["Status"].get("select") or {}).get("name") != "Aprovado" or not pr["Data"].get("date"):
            continue
        from datetime import datetime
        from zoneinfo import ZoneInfo
        ini = pr["Data"]["date"]["start"]
        if "T" in ini:
            ini = datetime.fromisoformat(ini).astimezone(ZoneInfo("America/Sao_Paulo")).isoformat()
        leg, tags = ler_txt(pr["Legenda"]).strip(), ler_txt(pr["Hashtags"]).strip()
        out.append({"date": ini[:10], "time": ini[11:16] or "18:00", "slug": ler_txt(pr["Slug"]),
                    "images": [i.strip() for i in ler_txt(pr["Imagens"]).split(",") if i.strip()],
                    "caption": leg + (f"\n\n{tags}" if tags else ""), "notion_id": p["id"]})
    return out


def marcar_publicado(page_id, ig, fb):
    req("PATCH", f"pages/{page_id}", {"properties": {
        "Status": {"select": {"name": "Publicado"}},
        "Instagram ID": {"rich_text": txt(str(ig or ""))},
        "Facebook ID": {"rich_text": txt(str(fb or ""))}}})


def capas():
    """Atualiza a capa de todos os posts (o Notion guarda a imagem antiga em cache pelo endereço)."""
    import time as _t
    base = os.environ["PUBLIC_BASE_URL"].rstrip("/")
    v = int(_t.time())
    n = 0
    for p in paginas():
        imgs = [i.strip() for i in ler_txt(p["properties"]["Imagens"]).split(",") if i.strip()]
        if imgs:
            req("PATCH", f"pages/{p['id']}", {"cover": {"type": "external", "external": {"url": f"{base}/{imgs[0]}?v={v}"}}})
            n += 1
    print(f"{n} capa(s) atualizadas.")


def reconciliar():
    """Deixa o Notion igual ao calendario.json: atualiza data, legenda, hashtags e capa dos posts que ficaram,
    manda para a lixeira (recuperável por 30 dias) os que saíram do calendário e não foram publicados,
    e cria os novos."""
    import time as _t
    base = os.environ["PUBLIC_BASE_URL"].rstrip("/")
    v = int(_t.time())
    cal = {p["slug"]: p for p in json.loads((ROOT / "posts/calendario.json").read_text())}
    vistos, arq, atu = set(), 0, 0
    for pg in paginas():
        slug = ler_txt(pg["properties"]["Slug"])
        status = (pg["properties"]["Status"].get("select") or {}).get("name")
        if slug not in cal:
            if status != "Publicado":
                req("PATCH", f"pages/{pg['id']}", {"archived": True}); arq += 1
            continue
        vistos.add(slug)
        if status == "Publicado":
            continue
        post = cal[slug]; leg, tags = separar(post["caption"])
        props = {"Data": {"date": {"start": f"{post['date']}T{post.get('time', '18:00')}:00{TZ}"}},
                 "Legenda": {"rich_text": txt(leg)}, "Hashtags": {"rich_text": txt(tags)},
                 "Post": {"title": txt(titulo(post))}, "Imagens": {"rich_text": txt(", ".join(post["images"]))},
                 "Slides": {"number": len(post["images"])}, "Formato": {"select": {"name": formato(post)}}}
        if post.get("pilar"):
            props["Tema"] = {"select": {"name": post["pilar"]}}
        req("PATCH", f"pages/{pg['id']}", {"properties": props,
             "cover": {"type": "external", "external": {"url": f"{base}/{post['images'][0]}?v={v}"}}})
        atu += 1
    print(f"{atu} atualizado(s), {arq} na lixeira.")
    sincronizar()


def datas():
    """Só atualiza a data dos posts não publicados para a do calendario.json (não mexe em legenda nem capa,
    para não apagar edições feitas no Notion) e cria as páginas dos posts novos."""
    cal = {p["slug"]: p for p in json.loads((ROOT / "posts/calendario.json").read_text())}
    mud = 0
    for pg in paginas():
        slug = ler_txt(pg["properties"]["Slug"])
        status = (pg["properties"]["Status"].get("select") or {}).get("name")
        if slug not in cal or status == "Publicado":
            continue
        post = cal[slug]; nova = f"{post['date']}T{post.get('time', '18:00')}:00.000{TZ}"
        atual = ((pg["properties"]["Data"].get("date") or {}).get("start") or "")
        if atual[:16] != nova[:16]:
            req("PATCH", f"pages/{pg['id']}", {"properties": {"Data": {"date": {"start": nova}}}}); mud += 1
    print(f"{mud} data(s) atualizada(s).")
    sincronizar()


if __name__ == "__main__":
    {"criar": criar, "sincronizar": sincronizar, "capas": capas, "reconciliar": reconciliar, "datas": datas}[sys.argv[1]]()
