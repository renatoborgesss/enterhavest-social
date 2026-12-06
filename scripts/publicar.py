"""Publica no Instagram os posts de posts/calendario.json (API oficial da Meta). Vários horários por dia."""
import argparse, json, os, pathlib, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import notion  # noqa: E402
GRAPH = f"https://graph.facebook.com/{os.getenv('GRAPH_VERSION', 'v21.0')}"


def api(method, path, **params):
    params["access_token"] = os.environ["IG_TOKEN"]
    data = urllib.parse.urlencode(params).encode()
    url = f"{GRAPH}/{path}" + ("" if method == "POST" else "?" + data.decode())
    req = urllib.request.Request(url, data=data if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Erro da API ({e.code}) em {path}: {e.read().decode()}")


def api_fb(method, path, token, **params):
    """Chamada não fatal (Facebook): devolve dict ou None e só avisa no log."""
    params["access_token"] = token
    data = urllib.parse.urlencode(params).encode()
    url = f"{GRAPH}/{path}" + ("" if method == "POST" else "?" + data.decode())
    req = urllib.request.Request(url, data=data if method == "POST" else None, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print(f"Aviso Facebook ({e.code}) em {path}: {e.read().decode()}")
        return None


def publicar_facebook(urls, legenda):
    """Publica o mesmo post na Página ligada ao Instagram. Falha aqui não impede o Instagram."""
    if os.getenv("FB_PUBLICAR", "1") != "1":
        return None
    contas = api_fb("GET", "me/accounts", os.environ["IG_TOKEN"], fields="id,name,access_token,instagram_business_account")
    pagina = next((c for c in (contas or {}).get("data", [])
                   if c.get("instagram_business_account", {}).get("id") == os.environ["IG_USER_ID"]), None)
    if not pagina:
        print("Aviso Facebook: Página ligada ao Instagram não encontrada (confira a permissão pages_manage_posts).")
        return None
    pid, tok = pagina["id"], pagina["access_token"]
    if len(urls) == 1:
        r = api_fb("POST", f"{pid}/photos", tok, url=urls[0], message=legenda)
        return r and (r.get("post_id") or r.get("id"))
    fotos = []
    for u in urls:
        r = api_fb("POST", f"{pid}/photos", tok, url=u, published="false")
        if not r:
            return None
        fotos.append(r["id"])
    extra = {f"attached_media[{i}]": json.dumps({"media_fbid": f}) for i, f in enumerate(fotos)}
    r = api_fb("POST", f"{pid}/feed", tok, message=legenda, **extra)
    return r and r.get("id")


def aguardar(container_id):
    for _ in range(36):
        status = api("GET", container_id, fields="status_code").get("status_code")
        if status == "FINISHED":
            return
        if status in ("ERROR", "EXPIRED"):
            sys.exit(f"Container {container_id} com status {status}")
        time.sleep(5)
    sys.exit(f"Container {container_id} não ficou pronto a tempo")


def url_ok(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
            return r.status == 200
    except Exception:
        return False


def ja_publicados():
    """Slugs já publicados (lê todos os registros em publicados/)."""
    slugs = set()
    for f in (ROOT / "publicados").glob("*.json"):
        try:
            slugs.add(json.loads(f.read_text())["slug"])
        except Exception:
            pass
    return slugs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="AAAA-MM-DD (padrão: hoje em Brasília)")
    ap.add_argument("--horario", help="HH:MM (padrão: próximo pendente)")
    ap.add_argument("--teste", action="store_true", help="só confere, não publica")
    a = ap.parse_args()

    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    hoje = a.data or agora.date().isoformat()
    if notion.ativo():
        cal = notion.calendario()
        print(f"Fonte: Notion ({len(cal)} posts aprovados)")
    else:
        cal = json.loads((ROOT / "posts/calendario.json").read_text())
        print("Fonte: posts/calendario.json")
    do_dia = sorted((p for p in cal if p["date"] == hoje), key=lambda p: p.get("time", "18:00"))
    if a.horario:
        do_dia = [p for p in do_dia if p.get("time", "18:00") == a.horario]
    feitos = ja_publicados()
    pendentes = [p for p in do_dia if a.teste or p["slug"] not in feitos]
    if not a.data and not a.horario:  # execução agendada: só o que já chegou a hora (margem de 45 min)
        limite = (agora + timedelta(minutes=45)).strftime("%H:%M")
        pendentes = [p for p in pendentes if p.get("time", "18:00") <= limite]
    if not pendentes:
        print(f"Nada pendente para {hoje}.")
        return
    post = pendentes[0]
    hora = post.get("time", "18:00")
    log = ROOT / f"publicados/{hoje}_{hora.replace(':', '')}.json"

    base = os.environ["PUBLIC_BASE_URL"].rstrip("/")
    urls = [f"{base}/{img}" for img in post["images"]]
    print(f"Post de {hoje} {hora}: {post['slug']} ({len(urls)} imagem(ns))")

    if a.teste:
        ruins = [u for u in urls if not url_ok(u)]
        print("Imagens acessíveis." if not ruins else "Imagens sem acesso público:\n" + "\n".join(ruins))
        perms = api_fb("GET", "me/permissions", os.environ["IG_TOKEN"]) or {}
        ok = {x["permission"] for x in perms.get("data", []) if x.get("status") == "granted"}
        print("Facebook: permissão pages_manage_posts " + ("OK" if "pages_manage_posts" in ok else "FALTANDO"))
        contas = api_fb("GET", "me/accounts", os.environ["IG_TOKEN"], fields="name,instagram_business_account") or {}
        pag = [c["name"] for c in contas.get("data", []) if c.get("instagram_business_account", {}).get("id") == os.environ["IG_USER_ID"]]
        print("Facebook: Página " + (pag[0] if pag else "NÃO encontrada"))
        print("\nLegenda:\n" + post["caption"])
        sys.exit(1 if ruins else 0)

    ig = os.environ["IG_USER_ID"]
    if len(urls) == 1:
        container = api("POST", f"{ig}/media", image_url=urls[0], caption=post["caption"])["id"]
    else:
        filhos = []
        for u in urls[:10]:
            filhos.append(api("POST", f"{ig}/media", image_url=u, is_carousel_item="true")["id"])
        for f in filhos:
            aguardar(f)
        container = api("POST", f"{ig}/media", media_type="CAROUSEL", children=",".join(filhos), caption=post["caption"])["id"]
    aguardar(container)
    media = api("POST", f"{ig}/media_publish", creation_id=container)["id"]

    fb = publicar_facebook(urls, post["caption"])
    print(f"Facebook: {fb}" if fb else "Facebook: não publicado")

    if post.get("notion_id"):
        notion.marcar_publicado(post["notion_id"], media, fb)

    log.parent.mkdir(exist_ok=True)
    log.write_text(json.dumps({"slug": post["slug"], "media_id": media, "facebook_post_id": fb,
                               "publicado_em": datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat()}, indent=2))
    print(f"Publicado: media_id {media}")


if __name__ == "__main__":
    main()
