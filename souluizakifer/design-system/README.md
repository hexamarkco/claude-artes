# Design system da Luiza: 5 estilos, 3 paletas cada

Estudo para escolher a identidade do `@souluizakifer`, feito a partir de cinco referências enviadas pelo Nick. O mesmo carrossel (6 lâminas, 1080 x 1350) aparece nas 15 combinações.

**Provisório:** o texto é exemplo e precisa da revisão da Luiza. A mulher das capas é fictícia, gerada por IA, e marca o lugar da foto real.

| Pasta | Ideia | Fontes | Foto da Luiza |
|---|---|---|---|
| `1-palavra` | Palavra gigante, com a mão por cima da letra | Inter Tight + Monsieur La Doulaise | Só na capa |
| `2-estudio` | Fundo liso de estúdio, itálica gorda e objetos | Instrument Sans + Playfair Display | Dispensável |
| `3-camadas` | Lista de afazeres passando por trás dela | Instrument Serif + Figtree | Só na capa |
| `4-assinatura` | Nome em caligrafia atravessando o carrossel | Playfair Display + Pinyon Script + Montserrat | Só na capa |
| `5-movimento` | Cena borrada, como quem está correndo | Inter Tight + Mr Dafoe | Só na capa |

## Escolhido: Assinatura, Ouro e verde

Testes do estilo, em `testes-assinatura/`, sem foto da Luiza e com texto de exemplo. Cores, fontes e a marca d'água `@souluizakifer` são fixas (a Luiza não tem logo); a ideia visual muda em cada post:

| Pasta | Formato | Ideia |
|---|---|---|
| `trabalho-em-casal` | carrossel, 5 lâminas | capa com prato-relógio marcando 18h; combinados em papéis sobre a toalha dourada |
| `bebe-no-plano` | carrossel, 6 lâminas | capa com o título no peito de um body gigante; cada informação é um cartão no varal |
| `culpa` | carrossel, 5 lâminas | capa com um celular gigante; a culpa é um contato que manda mensagem de madrugada |
| `post-descanso` | post único | plaquinha na maçaneta |
| `story-cafe` | story 1080 x 1920 | xícara com texto na borda e espaço para a enquete |

Fontes: **Playfair Display + Poppins**, com no máximo um destaque de peso por lâmina. Substituem Pinyon Script e Montserrat, que ficaram só na amostra original em `4-assinatura/`.

Grade, tamanhos e estrutura seguem o acabamento das artes da Kifer Saúde.

Para gerar: `node fonte/testes.js` ou `node fonte/testes.js culpa`.

## Continuidade

Cada carrossel é uma faixa de 6480 x 1350 cortada em seis. As fotos se dissolvem uma na outra, e os objetos ficam em cima dos cortes. Texto de leitura não cruza corte.

## Cores (`fonte/tokens.json`)

- `bg`: fundo; `bg2`: luz do estúdio
- `txt`: texto
- `ac` e `onAc`: etiqueta e texto sobre ela
- `ac2`: segundo destaque
- `tom` e `f`: cor e força da tinta aplicada sobre as fotos

## Gerar de novo

Layouts e textos em `fonte/estilos.js`; fotos e objetos em `fonte/fotos/`. Precisa de Node, Playwright e internet para as fontes.

```bash
node fonte/gerar.js            # tudo
node fonte/gerar.js estudio    # um estilo
```

Para trocar a mulher fictícia pela Luiza, substitua `mulher-casa.jpg` (cena), `mulher-casa-recorte.png` (sem fundo), `mulher-casa-maos.png` (só as mãos, na frente da palavra) e `mulher-casa-mov.jpg` (cena borrada), todas no mesmo enquadramento.
