# Design Enter Harvest: modelos de carrossel e infográfico

Leia em todo pedido de design. As regras de texto, cor, logo e CTA estão na skill `marca-enter-harvest` e valem sempre.

## Situação (28/12/2026)
- 10 modelos criados, 6 aprovados.
- Os modelos **ainda não estão no gerador oficial** (`gerador/`) nem no rodízio de capas. São amostras em `aprovacao/estilos-2027/`.
- O calendário e os estilos atuais não mudaram.

### Próximos passos, nesta ordem
1. Criar uma peça completa de cada modelo aprovado e mostrar ao responsável pela marca.
2. Só com o ok dele, criar os modelos em `gerador/`, em **arquivos novos**, sem apagar os estilos atuais.
3. Propor o texto para atualizar a skill da marca e o rodízio de capas.
4. Replicar no `social-template`, sem conteúdo da Enter Harvest, como pede o `CLAUDE.md`.

## Aprovados
| Nº | Nome | Tipo | Melhor uso | Cuidado |
|---|---|---|---|---|
| 1 | Foto limpa | Carrossel | Opinião, institucional | Depende de foto boa |
| 2 | Recorte | Carrossel | Listas, pecuária, humor | Cada foto precisa de recorte |
| 4 | Talão de pedido | Carrossel | Negociação, checklist, passo a passo | Menos impacto de longe |
| 7 | Saca | Carrossel | Polêmica, datas, campanhas | Cansa se repetir; pede título curto |
| 8 | Silos | Infográfico | Dados com fonte | Só para comparar números |
| 9 | Placas de campo | Infográfico | Funil, etapas | No máximo 5 etapas, texto curto |

## Reprovados
O responsável listou só os aprovados e **não disse o motivo** de deixar os outros fora. A última coluna é o ponto fraco apontado pelo Claude na apresentação, não a razão dele. Não use estes modelos sem ele pedir.

| Nº | Nome | O que era | Motivo do responsável | Ponto fraco apontado pelo Claude |
|---|---|---|---|---|
| 3 | Coluna | Palavra principal na vertical, na altura da página | Não informado | Só funciona com palavra final de 5 a 8 letras |
| 5 | Talhões | Lavoura vista de cima, com pivô dividido em partes | Não informado | Pode lembrar gráfico de pizza |
| 6 | Porteira | Porteira que abre a cada slide | Não informado | O efeito se perde para quem só vê a capa |
| 10 | Divisa | Comparação com a divisa entre duas cores avançando | Não informado | Só funciona com dois lados |

## Regras gerais
- Formato 1080x1350. Texto dentro da margem de 40 px, de preferência 56 a 72 px.
- Texto corrido de 38 px ou mais. Rótulos e fonte dos dados, no mínimo 28 px.
- Cores só da paleta: `#1F2B22`, `#2F6B3A`, `#6FAA5F`, `#E8B931`, `#F2F0E6`, `#0E1A12`, `#FFFFFF`. Amarelo é acento.
- Logo: colorido em fundo claro, negativo em verde escuro, branco em foto ou verde da marca. Arquivos em `aprovacao/estilos-2027/fonte/assets/`.
- Um assunto dominante por slide. O interno segue a mesma ideia da capa.
- Evite: degradê roxo, cards iguais, ícones genéricos, brilho, celular ou monitor como moldura, foto escurecida por inteiro e visual de banco de imagens.
- Não copie o design de outras marcas.
- Não use `dois-produtores-silo.jpg` como conversa de negócio: mostra um casal se beijando.

### Fontes
Unbounded e Inter são o padrão. Exceções dos modelos aprovados:
- **Kalam** (4): imita o preenchimento à mão.
- **Big Shoulders Stencil** (7): imita carimbo em saca. O "L" usa Big Shoulders comum, porque o "L" em estêncil parece "I.".

## Regras de cada estilo aprovado

### 1. Foto limpa
- A foto ocupa a página inteira, com a cor natural.
- O título fica na área calma da foto, em Unbounded 700, por volta de 80 px, em branco.
- Só escureça de leve a faixa atrás do texto. O assunto da foto fica sem filtro.
- Interno: se a foto não tiver área calma, estenda o topo com a cor da própria foto.

### 2. Recorte
- Fundo liso: verde da marca na capa, creme no interno.
- Assunto recortado passa na frente da última palavra do título. A palavra tem de continuar legível.
- Palavra principal em Unbounded 800, na largura da página (968 px).
- O número vai no brinco de gado amarelo.
- Prefira Nelore; a amostra usa vaca holandesa. Recorte com `scripts/recortar_foto.py` e confira as bordas.

### 4. Talão de pedido
- Folha creme com furos e picote no topo, segunda via amarela aparecendo atrás.
- Linhas e rótulos em verde da marca; preenchimento em Kalam.
- Na capa, deixe as últimas linhas da tabela em branco, para dar motivo de arrastar.
- Interno: três campos (sinal, o que acontece, o que fazer) e o visto do vendedor.

### 7. Saca
- Trama de ráfia, costura no topo e tinta gasta. O desgaste não pode atrapalhar a leitura.
- Capa em saca creme, com a palavra principal na faixa verde. Interno em saca verde, com etiqueta costurada.
- O texto explicativo fica na etiqueta, em Inter, sem desgaste.
- Use pouco: é o modelo mais marcante.

### 8. Silos
- Cada silo é um item. A altura do corpo é proporcional ao valor, com base no zero; o telhado tem tamanho fixo e não conta.
- Ordem do maior para o menor, valor em cima, nome embaixo. Só o destaque em amarelo.
- Até 7 silos. Fonte real sempre no rodapé.
- Os números da amostra vêm de `gerador/week1.py` (Novo CAGED 2025, só CLT). Confira na fonte antes de publicar.

### 9. Placas de campo
- Foto de lavoura com fileiras e céu livre para o título.
- Placas em zigue-zague, crescendo do fundo para a frente. A última é amarela e a maior.
- Cada placa: número, nome e uma linha curta, com 32 px ou mais.
- Rodapé verde escuro com logo e CTA.

## Onde está cada coisa
| Caminho | O que é |
|---|---|
| `aprovacao/estilos-2027/prancha-10-modelos.png` | Os 10 modelos lado a lado |
| `aprovacao/estilos-2027/numeradas/` | Uma imagem por modelo, de 01 a 10 |
| `aprovacao/estilos-2027/png/` | As 17 peças em 1080x1350 |
| `aprovacao/estilos-2027/fonte/modelos.py` | Desenho e texto de todos os modelos |
| `aprovacao/estilos-2027/fonte/render.js` | Transforma o HTML em PNG e avisa de texto cortado ou pequeno |
| `scripts/recortar_foto.py` | Recorta o assunto de uma foto |
| `scripts/instalar-skills.sh` | Instala as skills de design |

## Como gerar novas peças
Requer Python 3, Node e Playwright com Chromium (já vêm nas sessões do Claude Code na nuvem).

1. Leia este arquivo e a skill `marca-enter-harvest`.
2. Escolha um modelo **aprovado** pelo tipo de conteúdo. Estilo novo: rode antes `bash scripts/instalar-skills.sh`.
3. Em `aprovacao/estilos-2027/fonte/modelos.py`, copie o bloco `salva("NN-nome_...", ...)` do modelo, dê outro nome (exemplo: `04-talao-objecoes_capa`) e troque o texto e a foto. Não altere a amostra aprovada.
4. Gere:
   ```bash
   cd aprovacao/estilos-2027/fonte
   python3 modelos.py
   node render.js 04-talao-objecoes
   ```
   Sem o último argumento, gera tudo. O nome precisa começar com número. As imagens saem em `../png/`.
5. O `render.js` deve responder `ok` em cada peça. Ele não verifica texto girado, contraste nem sobreposição.
6. Abra cada imagem em 390 px de largura e confira leitura, contraste, texto cortado e logo.
7. Mostre ao responsável pela marca antes de publicar. Nada entra em `posts/calendario.json` sem o ok dele.

`visao_geral.py` com `prancha.js`, e `numeradas.py` com `numeradas.js`, refazem as pranchas das 10 amostras. Rode com só as amostras originais em `../png/`.
