"""Peças de teste dos estilos 2027 e dos 6 estilos antigos.
- Cada estilo novo: 3 peças (título curto, título longo, foto clara/escura ou outro fundo).
- Cada estilo antigo: 1 capa, para provar que nada quebrou.
- Folha com tudo (testes_2027/folha.jpg) e folha no tamanho de celular (testes_2027/celular.jpg).
Uso: python3 gerador/testes_2027.py"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import estilos_2027 as E
from PIL import Image, ImageDraw, ImageFont

OUT = HERE / "testes_2027"

CURTO = dict(titulo="3 erros na primeira visita", destaque="visita", tag="Prospecção", itens=[
    ("Falar de preço cedo", "Antes do diagnóstico, preço vira pedido de desconto.", "Pergunte do talhão primeiro."),
    ("Chegar sem saber da fazenda", "O produtor percebe em dois minutos.", "Pesquise área, cultura e revenda."),
    ("Sair sem próximo passo", "Visita sem combinado vira só conversa.", "Marque a volta antes de sair.")],
    cta="Salve e envie para alguém que vai começar no campo.")
LONGO = dict(titulo="O que a revenda ganha quando forma os próprios profissionais em vez de contratar pronto",
             destaque="contratar pronto", tag="Para empresas", itens=[
    ("Profissionais que conhecem o portfólio por dentro", "Quem foi formado na casa já chega sabendo o que vende, para quem e por quê, sem meses de adaptação."),
    ("Menos troca de equipe", "Quem cresce dentro tende a ficar mais tempo, e a carteira de clientes não sai junto quando alguém vai embora.")])
NUMERO = dict(titulo="5 sinais de que o produtor quer comprar", destaque="comprar", tag="Negociação", itens=[
    ("Pergunta da entrega", "Quem pergunta prazo já está imaginando o produto na fazenda."),
    ("Pede para repetir", "Ele quer ter certeza do que entendeu."),
    ("Chama alguém", "Se ele chama o sócio, o filho ou o gerente para ouvir, a conversa ficou séria.", "Repita a proposta para os dois.")])

UF = [("SP", 2886), ("MG", 2427), ("PR", 2158), ("MT", 1712), ("RS", 1640), ("GO", 1145), ("MS", 628)]
FONTE_UF = "Novo CAGED, 2025 (só CLT)"
ETAPAS = [("Lista", "Quem você quer atender"), ("Contato", "Ligação, mensagem, indicação"), ("Visita", "Conhecer a fazenda e o problema"),
          ("Proposta", "Solução e condições na mesa"), ("Pedido", "Fechamento e acompanhamento")]

TESTES = [
    # Foto limpa
    ("foto_limpa-1-curto-escura", dict(estilo="foto_limpa", fotos=["trator-pulverizando-aereo", "celular-curral"], **CURTO), (0, 1, 4)),
    ("foto_limpa-2-longo", dict(estilo="foto_limpa", fotos=["homem-maquinas", "dois-homens-campo"], foco=(.5, .4), **LONGO), (0, 1)),
    ("foto_limpa-3-curto-clara", dict(estilo="foto_limpa", fotos=["colheitadeiras-duas", "silos-caminhoes"], area="topo", **NUMERO), (0, 1)),
    # Recorte
    ("recorte-1-curto", dict(estilo="recorte", recorte="vaca-holandesa", recortes=["homem-celular"], **CURTO), (0, 1, 4)),
    ("recorte-2-longo", dict(estilo="recorte", recorte="dois-homens-campo", recorte_x=560, recorte_y=560, recorte_w=380, recortes=[], **LONGO), (0, 1)),
    ("recorte-3-numero", dict(estilo="recorte", recorte="vaca-holandesa", recortes=["dois-homens-campo"], recortes_w=420, **NUMERO), (0, 3)),
    # Talão
    ("talao-1-curto", dict(estilo="talao", rotulos=("Erro", "O que acontece", "O que fazer"), **CURTO), (0, 1, 4)),
    ("talao-2-longo", dict(estilo="talao", rotulos=("Ganho", "Por quê", "Na prática"), colunas=("Nº", "Ganho", "Tem?"), **LONGO), (0, 1)),
    ("talao-3-numero", dict(estilo="talao", rotulos=("Sinal do produtor", "O que acontece", "O que fazer"), colunas=("Nº", "Sinal do produtor", "Viu?"), **NUMERO), (0, 3)),
    # Saca
    ("saca-1-curto", dict(estilo="saca", **CURTO), (0, 1, 4)),
    ("saca-2-longo", dict(estilo="saca", **LONGO), (0, 1)),
    ("saca-3-numero", dict(estilo="saca", **NUMERO), (0, 3)),
    # Silos (sem foto: varia o fundo)
    ("silos-1-curto-escuro", dict(estilo="silos", titulo="Onde o agro mais contrata no comercial", sub="Admissões em funções comerciais do agro, em 2025",
                                  itens=UF, fonte=FONTE_UF, cta="Salve e envie para quem quer entrar no comercial."), (0,)),
    ("silos-2-longo-escuro", dict(estilo="silos", titulo="Os cinco estados que mais abriram vagas com carteira assinada em funções comerciais do agro no ano passado",
                                  itens=UF[:5], fonte=FONTE_UF, destaque="MT"), (0,)),
    ("silos-3-claro", dict(estilo="silos", fundo="claro", titulo="Admissões no comercial do agro", sub="Funções comerciais, 2025", itens=UF, fonte=FONTE_UF), (0,)),
    # Placas
    ("placas-1-curto-media", dict(estilo="placas", titulo="O funil do RTV", sub="Da lista ao pedido, uma placa de cada vez.", etapas=ETAPAS), (0,)),
    ("placas-2-longo-escura", dict(estilo="placas", ft="trator-por-do-sol", foco=(.5, .5), titulo="Como uma revenda organiza a semana do time comercial na safra",
                                   etapas=[("Segunda", "Agenda e rota de visitas da semana"), ("Terça a quinta", "Visitas, diagnóstico e propostas no campo"),
                                           ("Sexta", "Pedidos, pendências e relatório"), ("Sábado", "Pós-venda e retorno aos produtores")]), (0,)),
    ("placas-3-curto-clara", dict(estilo="placas", ft="soja-neblina", foco=(.5, .5), titulo="Do contato ao pedido",
                                  etapas=[("Contato", "Primeira conversa"), ("Visita", "Ver o problema no talhão"), ("Pedido", "Fechar e acompanhar")]), (0,)),
]


def antigos():
    """Uma capa de cada estilo antigo, pelo mesmo caminho do gerador oficial (fotos_mes)."""
    import capas_rodizio as CRZ, fotos_mes as FM, estilos_foto as EF, week1, render2
    from playwright.sync_api import sync_playwright
    css = render2.BASE + EF.CSS + CRZ.CSS + render2.R4 + week1.INFO_X + FM.CSS_X
    fotos = ["soja-lavoura", "picape-terra", "silos-milho", "aperto-maos", "trator-campo", "homem-celular-campo"]
    feitos = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for i, (e, ft) in enumerate(zip(CRZ.ESTILOS, fotos), 1):
            h = CRZ.capa(e, ft, "3 erros na primeira visita", "Salve para a próxima rota.", "Prospecção")
            pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{h}</body></html>")
            pg.wait_for_timeout(150); pg.evaluate(CRZ.SCALE); pg.evaluate(FM.FIT); pg.evaluate(CRZ.FIT)
            arq = OUT / f"antigo-{i}-{e}_01.png"; pg.screenshot(path=str(arq)); feitos.append(arq)
        br.close()
    return feitos


def integracao():
    """Conteúdo real do calendário passando pelo gerador oficial (fotos_mes) com estilos 2027: prova o encaixe."""
    import fotos_mes as FM, mes, conteudo_v2
    mes.editorial, mes.glow, mes.info = FM.editorial, FM.glow, FM.info
    escolha = {"E": "talao", "G": "saca", "I": "placas"}; feitos = {}
    for pil, slug, kind, data, cap in conteudo_v2.POSTS:
        if kind in escolha and kind not in feitos:
            FM.Ctx.tema = mes.NOME.get(pil, "Humor"); FM.Ctx.estilo = escolha[kind]
            slides = FM.info_2027(*data[:4], extra=data[4:]) if kind == "I" else mes.build(pil, kind, data)[1]
            nome = f"integracao-{escolha[kind]}-{slug}"
            feitos[kind] = E.renderizar(slides[:2], OUT, nome, jpg=False)
    return feitos


def folha(grupos, arq, w=270, rot=True):
    h = int(w * 1350 / 1080); m = 14; tit = 30
    lin = sum(1 for _ in grupos)
    larg = max(len(p) for _, p in grupos) * (w + m) + m + 330
    im = Image.new("RGB", (larg, lin * (h + m + tit) + m), "#FFFFFF"); d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 22)
    except Exception:
        f = ImageFont.load_default()
    y = m
    for nome, pecas in grupos:
        d.text((m, y + tit // 2 + h // 2 - 20), nome, fill="#1F2B22", font=f)
        x = 330
        for p in pecas:
            t = Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS); im.paste(t, (x, y + tit)); x += w + m
        y += h + m + tit
    im.save(arq, quality=88)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*"):
        f.unlink()
    relatorio = {}; grupos = []
    for nome, spec, quais in TESTES:
        avisos = E.checar_texto(spec)
        slides = E.gerar(spec)
        esc = [slides[i] for i in quais if i < len(slides)]
        rel = E.renderizar(esc, OUT, nome, jpg=False)
        for k, v in rel.items():
            relatorio[k] = avisos + v
        grupos.append((nome, sorted(OUT.glob(f"{nome}_*.png"))))
    for rel in integracao().values():
        relatorio.update(rel)
    grupos.append(("gerador oficial", sorted(OUT.glob("integracao-*.png"))))
    for p in antigos():
        relatorio[p.name] = []
    grupos.append(("estilos antigos", sorted(OUT.glob("antigo-*.png"))))
    folha(grupos, OUT / "folha.jpg")
    folha(grupos, OUT / "celular.jpg", w=390)
    (OUT / "relatorio.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=1))
    ruins = {k: v for k, v in relatorio.items() if v}
    print(len(relatorio), "imagens;", len(ruins), "com aviso")
    for k, v in ruins.items():
        print(" ", k, v)
