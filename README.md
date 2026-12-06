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

## Estrutura
- `posts/calendario.json`: lista de posts, cada um com `date`, `time`, `slug`, `images` e `caption`
- `posts/*.jpg`: imagens 1080×1350
- `scripts/publicar.py`: publica o post do horário (carrossel ou imagem única)
- `publicados/`: um registro por post publicado. O script não publica de novo nenhum `slug` que já esteja registrado aqui
- `.github/workflows/publicar.yml`: os 3 horários diários e o botão de execução manual

## Como funciona
1. O GitHub dispara nos horários do cron: 12h, 15h e 21h UTC.
2. O script pega o primeiro post de hoje ainda não publicado cujo horário já chegou (com margem de 45 min).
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
