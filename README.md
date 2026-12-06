# Enter Harvest — publicação automática no Instagram

Todo dia, às **9h, 12h e 18h** (Brasília), o GitHub Actions publica no @enterharvest os posts listados em `posts/calendario.json`, pela API oficial da Meta.

Calendário atual: **06/12/2026 a 04/01/2027**, com 3 posts por dia (carrosséis e infográficos).

## Notion (calendário visual)
O banco **Posts Enter Harvest**, na página "Calendário de Posts" do Notion, é a fonte da verdade.
- Visões: **Calendário** (3 posts por dia), **Posts com imagem** (capa, legenda, hashtags, status e data) e a tabela.
- Edite a legenda, as hashtags ou a data no Notion: a mudança vale no próximo horário.
- Só é publicado o que estiver com Status **Aprovado**. Depois de postar, o robô muda para **Publicado** e grava os IDs.
- Lote novo: Actions → **Notion** → `sincronizar` envia os posts novos do `calendario.json`.
- Secret: `NOTION_TOKEN`. O ID do banco fica em `notion.json`.

## Formatos
### 1. Tipo de post
| Tipo | O que é | Slides |
|---|---|---|
| Carrossel editorial (`E`) | Uma ideia por slide, frase forte | 2 a 8 |
| Carrossel de cards (`G`) | Capa, 3 a 5 cards numerados e uma chamada final | 5 a 7 |
| Infográfico (`I`) | Imagem única, com 4 ou 5 blocos | 1 |

### 2. Pautas
| Formato | Exemplo | Tipo |
|---|---|---|
| Opinião / polêmica (12h) | "Diploma não vende. Postura vende." | E |
| Passo a passo | "Como pedir aumento", "Como contratar em 2027" | E ou G |
| Lista | "5 perguntas que destravam uma negociação" | G |
| 5 mitos | Carreira, contratação, negociação | G |
| Ranking | "Os 3 erros mais comuns" | G |
| Checklist | Visita, entrevista, integração, fim de ano | I |
| Comparação | RTV × ATV × interno, CLT × PJ | G |
| Antes e depois | Contratar antes e depois da Enter Harvest | G |
| Perguntas frequentes | Participantes, empresas, ser RTV | G |
| Dados (sempre com fonte; média, não promessa) | Salários, custo do funcionário, contratações | I |
| Quiz | "Objeção, pergunta, negociação ou rejeição?" | G |
| Institucional | O que é, produtos, diferenciais, como funciona | G ou I |
| Objeção na prática | "Está caro. E agora?" | E ou G |
| Humor | "Passa lá na fazenda, é pertinho" | E (2 slides) |
| Data especial | Natal, Ano-Novo | E |

Grade diária: **9h** educativo · **12h** opinião · **18h** Enter Harvest, dados ou formatos novos.

### 3. Estilos visuais
- **Capa (rodízio fixo, um por post):** 1 Bilhete · 2 Faixa de dados · 3 Fita amarela · 4 Cinema · 5 Tela retrô · 6 Celular → volta ao 1. Os infográficos também seguem o rodízio. Código: `gerador/capas_rodizio.py`.
- **Slides internos:** numerados, em verde escuro e amarelo, com destaques e círculos. O último slide fecha com uma foto. Código: `gerador/fotos_mes.py`.
- **Guardados como modelo:** Editorial, Verde com brilho, Infográfico em blocos (`week1.py`), Pôster, Grade numerada e Perfil no celular (`estilos_foto.py`).

## Acionamento (cron-job.org)
O agendamento do próprio GitHub falha no horário cheio. Por isso o robô é acionado por fora, pelo **cron-job.org** (grátis):
- **Horários:** 9h01, 9h16, 12h01, 12h16, 18h01 e 18h16 (America/Sao_Paulo). A chamada das :16 é só reserva; um post nunca sai duas vezes.
- **Chamada:** `POST https://api.github.com/repos/<dono>/<repo>/actions/workflows/publicar.yml/dispatches`
- **Cabeçalhos:**
  - `Authorization: Bearer <token>`
  - `Accept: application/vnd.github+json`
  - `X-GitHub-Api-Version: 2022-11-28`
  - `Content-Type: application/json`
- **Corpo:** `{"ref":"main","inputs":{"teste":"false"}}`
- **Token:** do tipo fine-grained, só neste repositório, com a permissão **Actions: Read and write**.
- O agendamento a cada 15 min do GitHub continua ligado como reserva.

## Stories
Todo post do feed também sai nos **stories** do Instagram e da Página do Facebook, logo depois do feed.
- Formato 1080×1920: a capa do post no centro, fundo com a própria capa desfocada, o aviso "Novo post no feed" e o @ embaixo, dentro da área segura.
- Imagens: `posts/story_<slug>.jpg`, geradas por `gerador/stories.py` (rode depois de cada lote novo ou imagem refeita).
- A API não coloca figurinhas (link, enquete). Se o story falhar, o post do feed não é afetado. Para desligar, crie a variável `STORIES_PUBLICAR=0`.

## Estrutura
- `posts/calendario.json`: lista de posts, cada um com `date`, `time`, `slug`, `images` e `caption`
- `posts/*.jpg`: imagens 1080×1350
- `scripts/publicar.py`: publica o post do horário (carrossel ou imagem única)
- `publicados/`: um registro por post publicado. O script não publica de novo nenhum `slug` que já esteja registrado aqui
- `.github/workflows/publicar.yml`: os 3 horários diários e o botão de execução manual

## Como funciona
1. O GitHub roda o robô a cada 15 minutos.
2. O script pega o primeiro post de hoje, ainda não publicado, cujo horário já chegou.
3. Ele cria o container na API da Meta, espera o processamento e publica.
4. O registro vai para `publicados/` e é salvo no repositório.

O GitHub pode atrasar alguns minutos em relação ao horário marcado. Carrosséis aceitam até 10 imagens.

## Execução manual
Actions → **Publicar no Instagram** → **Run workflow**:
- `data`: AAAA-MM-DD. Vazio = hoje
- `horario`: HH:MM. Vazio = próximo pendente
- `teste`: vem marcado. Marcado = só confere as imagens e mostra a legenda, sem publicar. Desmarque para publicar na hora

## Configuração (já feita)
- App Meta **Enter Harvest Publicador**, no portfólio Enter Harvest
- Usuário do sistema **enterharvest-bot** (Admin), com a Página, o Instagram e o app atribuídos
- Token sem expiração, com as permissões `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement` e `business_management`
- Secrets do GitHub: `IG_TOKEN` e `IG_USER_ID`
- Repositório **público**, porque a Meta baixa as imagens pelo link `raw.githubusercontent.com`

Se o token for revogado, gere um novo em business.facebook.com → Usuários do sistema → enterharvest-bot e substitua o secret `IG_TOKEN`.

## Novos lotes
1. Claude gera as imagens e atualiza o `calendario.json`.
2. Claude envia o lote direto para este repositório.
3. A publicação segue sozinha.

O conteúdo atual acaba em **04/01/2027**. O próximo lote precisa entrar antes disso.

## Cuidados
- O GitHub desativa agendamentos depois de 60 dias sem commits no repositório. Os registros de publicação já mantêm o repositório ativo.
- CTAs permitidos: "salve", "envie para alguém" e "siga".
- Nenhum post promete vaga, salário ou prazo. O profissional nunca paga; a empresa paga só quando contrata.
