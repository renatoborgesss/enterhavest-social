# Gerador de posts Enter Harvest

Monta as imagens (1080×1350) a partir de HTML e CSS, com Playwright.

## Estilos
| Estilo | Arquivo | Função |
|---|---|---|
| Editorial | `week1.py` | `editorial()` |
| Verde com brilho | `week1.py` | `glow()` |
| Infográfico em blocos | `week1.py` | `info()` |
| Pôster com foto | `estilos_foto.py` | `poster()` |
| Grade numerada com foto | `estilos_foto.py` | `grade()` |
| Cinematográfico | `estilos_foto.py` | `cinema()` |
| Perfil no celular | `estilos_foto.py` | `perfil()` |
| Foto limpa, Recorte, Talão, Saca (2027) | `estilos_2027.py` | `carrossel()` |
| Silos, Placas de campo (2027) | `estilos_2027.py` | `silos()`, `placas()` |

Detalhes dos estilos 2027 (parâmetros, quando usar, comandos): `docs/design-enter-harvest.md`.

Nos textos, `*palavra*` destaca a palavra em amarelo e `_palavra_` desenha um círculo em volta dela.

## Fotos
Ficam em `../assets/fotos/<nome>.jpg`. A lista está em `fontes.json` e as sugestões em `SUGESTOES.md`. Quando a foto ainda não existe, o post mostra um marcador "FOTO: <nome>".

## Uso
```bash
pip install playwright pillow && playwright install chromium
python amostra_foto.py      # prévia dos estilos com foto
python mes.py               # renderiza o lote de conteudo_mes.py e monta o calendário
```
