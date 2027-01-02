# Modelo de ficha

A ficha separa a ideia da produção. Quem cria decide tudo o que é direção de arte. Quem produz não precisa adivinhar nada. Uma ficha boa permite montar o carrossel sem fazer uma pergunta.

Onde fica: `<perfil>/fichas/<tema>/FICHA.md`, com uma linha no `README.md` da pasta `fichas/`. Exemplo completo em [consulta-de-pijama](../../../../kifer.saude/fichas/consulta-de-pijama/FICHA.md).

## Antes de escrever

- O tema está livre no histórico, e as capas vizinhas foram olhadas.
- Os fatos foram lidos hoje em fonte oficial.
- A ideia passou no teste da troca: com outro assunto, ela deixa de funcionar.
- A posição foi testada em um esboço, e não só imaginada. Um bloco cinza no lugar da foto já mostra se o layout é forte. **Se o esboço sem foto for fraco, a foto não salva.**

## Copie daqui

```markdown
# <Título do post>

Estado: pronta para produzir | capas mostradas em DD/MM | capa X escolhida por <Luiza ou Nick> em DD/MM | arte feita
Perfil, formato e número de lâminas. Data de publicação, ou sem data.

## A ideia em uma frase
## Por que só serve para este tema
## O que acontece ao longo do carrossel
Como o elemento principal muda, anda, abre ou termina.

## As três capas
Para cada uma: a ideia, o título exato, o que ocupa a tela, em que proporção, o pedido de imagem.
São ideias de famílias diferentes. Diga qual você recomenda e por quê.

## Lâmina por lâmina
| Lâmina | Texto final | Desenho | Posição e escala | O que passa para a próxima |
Posição em pixels dentro de 1080 x 1350, com fundo em código de cor. Um elemento manda em cada uma.

## Cortes
1/2, 2/3, 3/4... o que atravessa cada um, em que altura. Ou "corte seco".

## Imagens a gerar
Nome do arquivo, tamanho, pedido pronto para colar, fundo transparente ou tela cheia,
e como conferir se serviu. Poucas imagens, cada uma com função.

## Se escolherem outra capa
Uma linha por lâmina, com o que muda no desenho. O texto continua valendo.

## O que evitar neste post
## Legenda
## Fatos e fontes
Cada frase do post, a fonte, o endereço e a data da leitura. O que conferir antes de publicar.
```

## Arquivos que acompanham

| Arquivo | Para quê |
|---|---|
| `esboco.jpg` e `esboco-capas.jpg` | mostram posição e escala, com blocos riscados no lugar das imagens |
| `base.png` | a faixa com fundo, desenho e texto prontos, sem as imagens |
| `texto-b.png`, `texto-c.png` | camada de texto das capas de tela cheia |
| `montagem.json` | onde cada imagem encaixa. É só mudar o número para mover |
| `base.py` | gera a base de novo, se um texto ou uma cor mudar |
| `imagens/` | onde o produtor salva o que gerou |

Com isso, `scripts/montar_ficha.py` monta as capas e o carrossel só com Pillow, sem navegador. A tipografia e a continuidade saem exatas mesmo no ambiente mais simples. Se a ficha não tiver base, as medidas da tabela precisam bastar.
