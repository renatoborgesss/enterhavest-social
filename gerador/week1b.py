import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from week1 import editorial, glow, info, b, INFO_X, HT, POSTS as P1
from render2 import BASE, R1, R3, R4, VE, VM, VC, PC, blk
from playwright.sync_api import sync_playwright
from PIL import Image

safra = ('<div class="grid">' + blk(1, VC, "Centro-Oeste", "Pico em jan–fev e agosto", (0, 1, 7)) + blk(2, VM, "Sul", "Pico em março", (2,))
         + blk(3, VE, "Sudeste", "Pico em mar–abr e agosto", (2, 3, 7)) + blk(4, PC, "Todas as regiões", "Contratam menos em nov–dez", ()) + "</div>")
jeitos = [("Ativa", "Você vai até o produtor: visita, ligação, mensagem."), ("Reativa", "O produtor vem até você: conteúdo, eventos, anúncios."),
          ("Indicação", "Um cliente satisfeito apresenta outro."), ("Canais", "Revendas, cooperativas e parceiros vendem junto.")]
jeitos_body = ('<div class="grid">' + "".join(b(i + 1, [VC, VM, VE, PC][i], t, s, "st j") for i, (t, s) in enumerate(jeitos))
               + f'</div><div style="margin-top:20px">{b(5, "#E8B931", "Misto", "Combinar os quatro jeitos.", "st j ms")}</div>')
X = INFO_X + ".j{min-height:250px}.j .bs{font-size:28px}"

NEW = [
 ("10-12_cliente-ideal", "glow", glow("Antes de pegar a estrada, defina seu <span class=a>cliente ideal</span>.", "5 perguntas para responder", [
    ("Pergunta 1", "leaf", "Cultura ou criação", "Qual cultura ou criação ele tem?"),
    ("Pergunta 2", "clip", "Tamanho", "Qual o tamanho da área ou do rebanho?"),
    ("Pergunta 3", "mega", "Região", "Em que região ele está?"),
    ("Pergunta 4", "leaf", "Problema", "Qual problema o seu produto resolve para ele?"),
    ("Pergunta 5", "clip", "Decisor", "Quem decide a compra na fazenda?")],
    "Cliente ideal definido: menos estrada, mais <span class=a>venda</span>. Salve.", "Prospecção"),
  "Visitar todo mundo cansa e vende pouco. Comece definindo para quem você vende.\n\nSalve e monte o seu cliente ideal."),
 ("11-12_infografico-safra", "info", [info("O calendário da safra é o calendário das <i>contratações</i>", "Admissões em funções comerciais do agro, média 2023–2025",
    safra, "Na sua região, quando as revendas mais contratam? <b>Salve.</b>", "Fonte: Novo CAGED, microdados, média 2023–2025 · @enterharvest")],
  "Quer entrar no comercial do agro? Prepare-se agora: o começo do ano é quando mais se contrata no Centro-Oeste.\n\nNa sua região, quando as revendas mais contratam? Salve."),
 ("10-12_esta-caro", "ed", editorial([
    ("“está <span class=a>caro</span>.” e agora?", "Negociação na prática."),
    ("não discuta preço de cara. primeiro, <span class=a>entenda.</span>", ""),
    ("“compreendo. ninguém quer pagar mais do que deve.”", "1. Acolha"),
    ("“além do preço, tem mais alguma coisa?”", "2. Isole a objeção"),
    ("“posso mostrar por que o valor é esse?”", "3. Explique o valor"),
    ("acolha, isole e explique o <span class=ring>valor.</span>", "Resumo"),
    ("salve para a próxima vez que ouvir “está <span class=a>caro</span>”.", "")], "Negociação<br>no agro"),
  "“Está caro” quase nunca é só sobre preço. Descubra o que está por trás antes de dar desconto.\n\nSalve para a próxima visita."),
 ("11-12_escuta", "glow", glow("Você <span class=a>escuta</span> ou só espera a sua vez de falar?", "5 sinais de alerta", [
    ("Sinal 1", "mega", "Interrompe", "Você interrompe o produtor."),
    ("Sinal 2", "clip", "Apressa", "Apresenta o produto antes de entender o problema."),
    ("Sinal 3", "leaf", "Não pergunta", "Não faz perguntas abertas."),
    ("Sinal 4", "clip", "Não anota", "Não anota o que ele disse."),
    ("Sinal 5", "mega", "Esquece", "Na visita seguinte, não lembra o que ele pediu.")],
    "Na visita, ouça mais do que <span class=a>fala</span>. Envie para o seu time.", "Soft skills"),
  "Quem escuta descobre o problema real. E quem descobre o problema vende a solução certa.\n\nEnvie para o seu time."),
 ("12-12_infografico-prospeccao", "info", [info("5 jeitos de encontrar <i>cliente</i> no agro", "Prospecção: não dependa de um jeito só",
    jeitos_body, "Qual desses você mais usa? <b>Salve.</b>", "Enter Harvest · Prospecção no agro · @enterharvest")],
  "Depender de um jeito só de prospectar deixa a carteira vazia na entressafra.\n\nQual desses você mais usa? Salve."),
 ("13-12_recem-formado", "ed", editorial([
    ("recém-formado: por onde <span class=a>começar?</span>", "Carreira no agro."),
    ("escolha uma região e conheça as culturas dela.", "Passo 1"),
    ("faça contato com revendas e distribuidores locais.", "Passo 2"),
    ("aprenda o básico: escuta, proposta e <span class=a>retorno.</span>", "Passo 3"),
    ("tire a cnh, se ainda não tem.", "Passo 4"),
    ("busque um programa de formação <span class=a>comercial.</span>", "Passo 5"),
    ("envie para um colega de <span class=ring>turma.</span>", "")], "Carreira<br>no agro"),
  "Formou e não sabe o próximo passo? Comece por aqui.\n\nEnvie para quem também está nessa."),
 ("13-12_humor-vou-pensar", "ed", editorial([
    ("produtor: “vou pensar.” rtv: volta <span class=a>na semana que vem.</span>", "Paciência é técnica."),
    ("é assim ou <span class=ring>não é?</span>", "")], "Humor<br>no campo", last_bl="Envie para um RTV."),
  "Paciência também é técnica de venda.\n\nEnvie para um RTV."),
]

# Cronograma 2 por dia (12h e 18h). 07/12 18h já publicado em 05/12.
SLOTS = [("2026-12-07", "12:00", "08-12_rtv"), ("2026-12-07", "18:00", "07-12_enter-harvest"),
         ("2026-12-08", "12:00", "09-12_infografico-uf"), ("2026-12-08", "18:00", "10-12_quiz-objecao"),
         ("2026-12-09", "12:00", "11-12_postura"), ("2026-12-09", "18:00", "12-12_infografico-objecoes"),
         ("2026-12-10", "12:00", "10-12_cliente-ideal"), ("2026-12-10", "18:00", "10-12_esta-caro"),
         ("2026-12-11", "12:00", "11-12_infografico-safra"), ("2026-12-11", "18:00", "11-12_escuta"),
         ("2026-12-12", "12:00", "12-12_infografico-prospeccao"), ("2026-12-12", "18:00", "13-12_humor-cha-de-cadeira"),
         ("2026-12-13", "12:00", "13-12_recem-formado"), ("2026-12-13", "18:00", "13-12_humor-vou-pensar")]

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "semana1b"; out.mkdir(exist_ok=True)
    for f in out.glob("*"): f.unlink()
    old = {p["slug"]: p for p in json.loads(pathlib.Path(__file__).resolve().parent.parent / "posts/calendario.json".read_text())}
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for slug, kind, slides, cap in NEW:
            css = {"ed": R1, "glow": R3, "info": R4 + X}[kind]; imgs = []
            for i, h in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset=utf-8><style>{BASE}{css}</style></head><body>{h}</body></html>"); pg.wait_for_timeout(150)
                png = out / f"{slug}_{i:02d}.png"; pg.screenshot(path=str(png))
                jpg = png.with_suffix(".jpg"); Image.open(png).convert("RGB").save(jpg, quality=92); png.unlink(); imgs.append(jpg.name)
            old[slug] = {"slug": slug, "images": imgs, "caption": cap + "\n\n" + HT}
        br.close()
    cal = [{"date": d, "time": t, **{k: v for k, v in old[s].items() if k not in ("date", "time")}} for d, t, s in SLOTS]
    (out / "calendario.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2))
    print(len(list(out.glob("*.jpg"))), len(cal))
