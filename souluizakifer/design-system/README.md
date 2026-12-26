# Design system da Luiza: 5 estilos, 3 paletas cada

Estudo para escolher a identidade do `@souluizakifer`. O mesmo carrossel de apresentação (6 lâminas, 1080 × 1350) aparece nas 15 combinações, para comparar só o visual.

O texto é um **exemplo** e precisa da revisão da Luiza. As ilustrações com a etiqueta "foto real aqui" marcam o lugar das fotos dela.

| Pasta | Ideia | Títulos | Textos | Precisa de foto? |
|---|---|---|---|---|
| `1-mural` | Porta da geladeira: ímãs, bilhetes, desenho de criança | Bagel Fat One | Patrick Hand | Pouca |
| `2-revista` | Capa de revista com a Luiza na capa | Bodoni Moda | Figtree | Muita, e boa |
| `3-cartaz` | Letras enormes e pratinhos equilibrados | Dela Gothic One | Rubik | Nenhuma |
| `4-recorte` | Papel recortado, a mãe e os quatro filhos em formas | Gloock | Outfit | Opcional |
| `5-diario` | Página calma, foto pequena e anotação à mão | Instrument Serif | Figtree + Nothing You Could Do | Sim, do dia a dia |

## Cores

Os códigos estão em `fonte/tokens.json`. Cada cor tem a mesma função em todos os estilos:

- `bg`: fundo principal
- `paper`: papel, cartões e fundo claro
- `ink`: texto
- `a`: cor de destaque
- `b`, `c`, `d`: apoio (ilustração, blocos e formas)
- `onA`: texto sobre a cor de destaque

## Regras comuns

- Margem de 80 a 90 px em volta do texto.
- Texto corrido com 36 px ou mais; uma ideia por lâmina.
- Uma paleta por carrossel, sem misturar.
- O número quatro é o fio da marca: quatro formas, quatro pratos, quatro pares de tênis.

## Regras por estilo

- **Mural:** título em letra-ímã com no máximo 10 letras. Bilhetes inclinados até 3°, sempre com um ímã.
- **Revista:** o nome LUIZA fica só na capa. Serifa grande, linhas finas, uma foto dominante por lâmina.
- **Cartaz:** título em maiúsculas ocupando a largura toda. Cor chapada, sem sombra nem degradê.
- **Recorte:** formas irregulares com sombra curta. A família de formas aparece na capa e no fechamento.
- **Diário:** muito espaço vazio. Itálico em uma palavra por título e uma anotação à mão por lâmina.

## Gerar de novo

Textos e layouts estão em `fonte/estilos.js`, cores em `fonte/tokens.json`. Precisa de Node, Playwright e internet para baixar as fontes.

```bash
node fonte/gerar.js
```

## Referências vistas no Pinterest

- [Carrossel criativo Instagram](https://br.pinterest.com/ideas/carrossel-criativo-instagram/911030918995/)
- [Carrossel social media](https://br.pinterest.com/ideas/carrossel-social-media/954300729893/)
- [Carousel Instagram, pasta de regiane9127](https://br.pinterest.com/regiane9127/carousel-instagram/)
- [Posts Digi.Girls e empreendedorismo](https://br.pinterest.com/digi_girls/posts-digigirls/)

O que aparece mais: foto da própria pessoa na capa, título grande sobre a foto, serifa itálica misturada com letra reta, pessoa recortada com contorno branco e etiquetas coloridas. Os estilos foram desenhados antes de ver estas páginas e não copiam nenhuma delas.
