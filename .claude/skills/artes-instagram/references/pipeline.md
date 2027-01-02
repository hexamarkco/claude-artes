# Pipeline técnico

## Estrutura de um post

```
kifer.saude/2027-05/meu-tema/
  01.jpg 02.jpg ...        lâminas finais, 1080 x 1350, JPG
  fonte/
    arte.py                desenho da faixa
    legenda.md             legenda, fontes e o que rever
    imagens/               fotos e recortes usados, se a licença permitir
    _conferir/             folhas de conferência, não vão para o GitHub
```

Guardar a `fonte/` ao lado é o que deixa outra pessoa ou outra IA corrigir uma palavra sem refazer tudo. As artes feitas até 28/12/2026 não têm `fonte/` no repositório. Os exemplos que têm código estão em `exemplos/`.

## Começar

```bash
git clone --depth 1 https://github.com/hexamarkco/claude-artes.git
cd claude-artes
python -m pip install pillow playwright
python -m playwright install chromium      # pule se já houver Chrome ou Edge
python .claude/skills/artes-instagram/scripts/checar_ambiente.py
```

O repositório tem muitas imagens. Para baixar só o necessário para desenhar (troque `2027-04` pelo mês da arte nova, e some `kifer.saude/2027-01/reels` se for vídeo):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/hexamarkco/claude-artes.git
cd claude-artes && git sparse-checkout set marca .claude .agents andamento kifer.saude/2026-12/mei-v2 kifer.saude/2027-01/amil-bronze-mais kifer.saude/2027-01/meu-ano kifer.saude/2027-04
```

## Desenhar

```python
# kifer.saude/2027-05/meu-tema/fonte/arte.py
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N = 5
o = chao(1, GO) + chao(2, TE) + chao(3, CR) + chao(4, SD) + chao(5, DD)
# o seu desenho entra aqui. x corre a faixa inteira. X(3) é o começo do slide 3
render(__file__, o, N)
```

```bash
python kifer.saude/2027-05/meu-tema/fonte/arte.py
```

`render` grava `01.jpg` em diante na pasta do tema e as folhas em `fonte/_conferir/`. Abra as folhas e depois cada lâmina.

### Peças do kit

São ferramentas soltas. **Nenhuma decide o layout.** HTML, CSS e SVG escritos à mão entram na mesma variável.

| Função | O que faz |
|---|---|
| `X(i)`, `W`, `H`, `A` | começo do slide i, largura, altura, margem |
| `chao(i, cor, n)` | fundo de um ou mais slides |
| `box(x, y, html, st)` | caixa em qualquer posição da faixa |
| `clip(i, html, n)` | prende um desenho a um slide, com as coordenadas da faixa |
| `col(i, html, top)` | coluna de texto na margem |
| `eb`, `olho`, `tit`, `h`, `p`, `nota`, `mao`, `pg` | textos nos estilos da marca |
| `plano(html, x, y, graus)` | texto deitado em superfície inclinada, como dobra de papel ou placa |
| `g_(...)` com `ci`, `rt`, `poli`, `pa`, `tr`, `tx`, `gt`, `icg` | desenho SVG: círculo, retângulo, polígono, caminho, traço, texto, grupo, ícone |
| `ic(nome, tam, cor)`, `quad` | ícone Phosphor. `icones('heart')` procura nomes, em inglês |
| `zap`, `zp` | logo oficial do WhatsApp e cartão de contato |
| `ks`, `kslinha`, `lock` | símbolo da Kifer, contorno para textura, assinatura. `lock` entra na capa e no último slide |
| `foto`, `img` | foto em janela, imagem solta |
| `PONTO(cor)` | pontilhado discreto para o `st` do `chao` |

Outra ferramenta serve igual, desde que respeite a faixa única e as fontes da marca: Figma, Illustrator, Canva, Node com Playwright (é o caso do gerador da Luiza).

## Motores que fotografam o HTML

O kit tenta nesta ordem e avisa qual usou. Force com a variável `KIFER_MOTOR`.

| Motor | Precisa de | Situação |
|---|---|---|
| `playwright` | `pip install playwright` e Chromium, Chrome ou Edge | testado em 29/12/2026, saída igual à original |
| `chrome` | só o navegador instalado, sem pacote Python | testado, igual |
| `webkit` | Linux com `python3-gi`, `gir1.2-webkit2-4.1`, `xvfb` | é o que gerou as artes de abril |
| `weasyprint` | `pip install weasyprint pymupdf` | último recurso. Quebra algumas linhas em outro ponto, porque mede o texto sem o aperto das letras. Use `white-space:nowrap` nos títulos e confira tudo |

Navegador fora do lugar comum: `KIFER_CHROME=/caminho/do/chrome`.

**Sem navegador e sem internet:** `scripts/faixa_pillow.py` desenha a faixa só com Pillow e fontTools (formas, texto, ícones, logos, foto, contato). Nenhuma arte aprovada saiu dele, é um plano reserva. O resultado depende ainda mais da sua revisão.

**Sem execução de código:** siga `sem-codigo.md`.

## Conferir

```bash
python .claude/skills/artes-instagram/scripts/conferir.py kifer.saude/2027-05/meu-tema
```

Gera três folhas: `tira-N.jpg` (três slides colados), `cortes.jpg` (cada linha de corte ampliada) e `grade.jpg` (a capa em 3:4 e em miniatura).

## Problemas conhecidos

- **Ícone não existe:** o kit mostra nomes parecidos. Os nomes são em inglês, com hífen.
- **Letra diferente do esperado:** a fonte não carregou. Confira se `marca/fontes` está completa.
- **Texto dentro do SVG não quebra sozinho.** Use `box` para texto com mais de uma linha.
- **Motor `webkit` trava sem dar erro:** instale também `python3-gi-cairo` e aponte `KIFER_PYTHON_GI` para um script que chame `dbus-run-session -- /usr/bin/python3.12 "$@"`.
- **Objeto em 3D sem gastar IA:** `kifer.saude/2027-01/sabor-energetico/fonte/lata.py` mostra um objeto no Blender (`pip install bpy`) com o rótulo desenhado em 2D.
- **Emoji na arte** sai diferente em cada sistema. Prefira ícone.
