# Ideia, roteiro e storyboard

## O mundo do vídeo

A metáfora do vídeo precisa **se mexer**. Pergunte: que lugar ou objeto faz, com movimento, o que o assunto faz?

| Vídeo | Mundo | O movimento conta o quê |
|---|---|---|
| Quanto subiu o seu plano | elevador | o reajuste sobe, bate no teto da ANS e, no plano de empresa, o teto quebra |
| Hospitais com pronto-socorro infantil | termômetro e mapa | o mercúrio sobe com a febre e vira a linha que liga os hospitais |
| Maternidades | varal | a câmera anda pelo varal, uma maternidade em cada body |
| MEI ou pessoa física | ringue de boxe | cada round é um critério, e termina empatado |
| Pronto-socorro na Zona Oeste | ambulância na avenida, à noite | as placas passam com o nome dos hospitais |
| Três perguntas antes de assinar | contrato, caneta e lupa | a caneta para no ar, a lupa acha as perguntas |
| Enfermaria ou apartamento | duas portas | a câmera entra em cada quarto |

O Nick achou o do elevador "muito foda". O que ele tem: objeto com personagem (o boleto que sorri e se assusta), número real em cima, uma regra visual simples (teto) e uma quebra no meio.

Não reuse esses mundos em outro tema.

## Estrutura que funcionou

| Trecho | Tempo | O que acontece |
|---|---|---|
| Gancho | 0 a 4,5 s | pergunta ou situação que a pessoa vive, com o objeto já em movimento |
| Conteúdo | 4,5 a 15 s | a lista, a comparação ou a explicação, um item por vez |
| Atenção | 15 a 20 s | a exceção, a regra ou o erro que quase ninguém conta |
| Convite | últimos 4 a 6 s | pergunta fácil, campo de comentário e assinatura |

Tempos reais dos sete: total de 23,6 a 27,6 s, virada do gancho entre 4,2 e 4,6 s, convite nos últimos 3,3 a 5,8 s. É referência, não fôrma.

**Gancho:** curto, direto, que dá vontade de ficar. "Passou mal na Zona Oeste? Sabe para onde ir?", "Não assina ainda.", "Internou. Quem dorme no quarto com você?". A Luiza gosta também de aberturas de segredo, como "Vou te contar um segredo". Troque a fórmula a cada vídeo.

**Meio:** ela pede cenas um pouco mais longas da segunda à quarta, ainda objetivas.

**Convite:** responder tem que ser fácil. "Comenta só o número", "Comenta 1 ou 2", "Qual dessas ninguém te contou?". Em vídeo de **anúncio**, a Luiza quer gatilhos que levem ao botão Saiba mais (curiosidade, identificação, perda evitada). Sem exagero nem promessa.

## Storyboard

Escreva antes de programar. Uma linha por cena:

```
00,0 a 04,6  RINGUE. Os dois entram e batem as luvas. TELA "Tem MEI e paga o plano no CPF?"
             VOZ  Você tem MEI e ainda paga o plano no CPF?
             SOM  sino do ringue, base começa em 1,5 s
             SAÍDA  a placa do round cai na frente e vira a cena 2
```

Cada cena responde: o que se vê, o texto exato, o que se mexe, o som, e **como passa para a próxima**. Depois desenhe um quadro de cada cena e veja a folha antes de animar.

## Texto na tela

- Até seis palavras por vez, em duas ou três linhas. Título de 100 a 190 px, apoio de 60 a 80 px, nunca menos de 34 px (só fonte e assinatura).
- Tempo de leitura: conte pelo menos um segundo para cada três palavras, mais meio segundo depois que o movimento para.
- Lista: um item a cada 0,9 a 2,3 s, e uma visão geral no fim para a pessoa salvar ou tirar print.
- Margem: use de x 80 a x 930, porque os botões do Reels cobrem a direita. Texto entre y 250 e y 1560, porque a legenda do aplicativo cobre embaixo.
- Destaque uma palavra ou número por cena, com a cor de destaque.

## Narração

Opcional. Os sete funcionam sem voz. Eles pensam em usar vozes próprias, e isso ainda não foi decidido.

- Escreva por cena, do jeito que se fala, com números por extenso. De 50 a 70 palavras em 25 segundos.
- A voz não lê a tela palavra por palavra. Ela completa.
- Os tempos das cenas ficam em variáveis no topo do arquivo. Com a voz gravada, ajuste só elas.
- **Nunca clone a voz de alguém sem o pedido expresso da própria pessoa.**

## Legendas de fala

Se houver voz, ponha legenda na tela: Poppins 600, de 48 a 56 px, até duas linhas, dentro da margem, sincronizada por frase. Nenhum dos sete tem, porque o texto da cena já cumpre esse papel. Portanto não há padrão aprovado de legenda de fala, mostre a eles antes.

## Legenda do post

Igual à da skill de artes: gancho, dois a quatro parágrafos curtos, como conferir a informação, pergunta e hashtags. Exemplos em `kifer.saude/2027-01/reels/legendas-videos-janeiro.txt`.
