# @kifer.saude

Kifer Saúde, corretora de planos de saúde no Rio de Janeiro. Público: famílias, MEI e pequenas empresas. O perfil educa, dá autoridade e leva ao WhatsApp pelo link da bio. O tom é de quem explica para um amigo, com humor quando cabe, sem atacar operadora.

## Cores

| Nome | Código | Uso |
|---|---|---|
| Terracota | `#872d13` | cor principal, fundos fortes, destaque sobre claro |
| Ferrugem | `#b04a24` | segundo tom de fundo e de forma |
| Coral | `#d9774a` | apoio quente |
| Dourado | `#e9c27a` | destaque sobre escuro, fundo chapado |
| Pêssego | `#f0cfc0` | apoio claro |
| Caramelo | `#c98a63` | apoio, traços |
| Bege | `#e6d2ba` | fundo claro |
| Creme | `#f2ebe3` | fundo claro |
| Quase branco | `#fbf6ef` | cartões e texto sobre escuro |
| Marrom | `#2e1a11` | fundo escuro e título sobre claro |
| Marrom de texto | `#4a2a1e` | texto corrido sobre claro |

- **Fique na paleta mesmo quando o tema sugere outra cor.** Campo verde, céu roxo e azul de hospital foram reprovados por destoar do feed.
- **Dourado chapado.** Degradê e efeito metálico foram reprovados.
- **Verde só no selo do WhatsApp** (`#25a75a`). Algumas peças antigas têm verde, amarelo vivo ou lilás (limões, ímãs, 03/03). São exceções que já passaram, não referência de cor.
- Fundo liso pede um detalhe quase da mesma cor: forma cortada, número gigante, mapa, logo em contorno, pontilhado. Tom sobre tom, grande e sem competir com o texto.
- Valores também em `marca/tokens.json`.

## Fontes

- **Sora** é a principal. Título em 800, contraste com 300 ou 400 na mesma frase, letras apertadas (-0,056 a -0,062 em).
- **Poppins** é a secundária. Texto corrido em 400, apoio em 500 e 600.
- **Homemade Apple** é a manuscrita, sempre a mesma, de vez em quando, para uma frase curta com jeito de recado. Nunca informação importante.
- Nada além dessas três.

## Logo e assinatura

- `marca/logos/kifer-ks.svg` é o símbolo oficial. Assinatura: símbolo pequeno mais "Kifer Saúde" em Sora 600, **na capa e no último slide**. Na capa, o símbolo tem de 40 a 56 px de largura, em um canto calmo, que muda de post para post. Regra de 01/01/2027, que troca a antiga, só no último slide.
- Como textura de fundo, use **grande, cortado e girado**, em contorno ou tom sobre tom. Nunca pequeno e reconhecível repetido, e não em todo post. A assinatura da capa é outra coisa, aparece uma vez e precisa ser lida.
- **WhatsApp:** só o logo oficial (`marca/logos/whatsapp.svg`). Eles não gostam da versão da biblioteca Phosphor, por isso ela foi retirada da lista de ícones.

## Fechamento padrão obrigatório dos carrosséis

A última lâmina é a exceção à liberdade visual das demais. Abra uma referência final aprovada real, como `kifer.saude/2027-03/medicos-da-familia/07.jpg` ou `kifer.saude/2027-03/preventivo-mudou/06.jpg`. Preserve a estrutura, hierarquia e posição dos componentes: fundo terracota, numeração dourada no topo à direita, título grande claro em Sora, apoio em Poppins, cartão creme arredondado com WhatsApp oficial, assinatura Kifer (KS dourado e wordmark claro) no rodapé. O elemento discreto tom sobre tom pode variar conforme a referência. Adapte apenas conteúdo, CTA e numeração ao assunto; não invente um novo layout de fechamento. Compare lado a lado com o aprovado, antes de entregar.

## Logos de operadoras

Nos posts sobre uma operadora, eles querem a **logo oficial em branco**, para combinar com o layout.

- Os arquivos **não estão no repositório**, porque são marcas de terceiros e não têm licença livre.
- Pegue no portal do corretor, no manual de marca ou no site oficial de cada operadora. Nunca redesenhe nem use uma imagem de busca.
- Das versões brancas usadas até aqui, só a da NotreDame era um arquivo branco oficial. As outras são a forma oficial pintada de branco. Diga isso a eles e lembre de confirmar com o gestor da operadora antes de publicar.

## Estilo desde 28/12/2026

- **Base 2D lisa.** Cor chapada, bordas limpas, **sem ruído ou sombra na base gráfica**. Isso não significa arte chapada, vazia, com fundo sólido e texto. Trabalhe a composição e a profundidade visual por enquadramento, escala, recortes, sobreposição intencional e artefatos significativos; não confunda simplicidade com desenho pobre.
- **3D só em um objeto ou outro**, quando encaixa (o urso de balões e a maquininha de notinha foram aprovados). Cartão, título e fundo nunca em 3D, e nada de misturar os dois na mesma cena.
- **Foto e ilustração editorial são bem-vindas**, em tela cheia, no meio ou recortadas, com gente, objetos e emoção. Gere com GPT Images os artefatos que não ganham qualidade sendo desenhados em código, e depois integre à composição HTML/SVG/Pillow com a tipografia da marca. A iluminação e o detalhe natural do objeto fotográfico não são ruído ou sombra da base gráfica. Não há obrigação de usar fotografia em todo post, mas também não há obrigação de fazer tudo em código.
- **Cada post tem o seu desenho.** Variar fundo, transição, tipo de capa e componente.
- O papel recortado de março (leão, planês, mão com cartão) foi aprovado **só para aquele mês**. Depois eles acharam ruído e sombra estranhos.

## Onde estão as artes

`kifer.saude/<ano-mês>/<tema>/01.jpg`, com índice em `kifer.saude/README.md`. A coluna "Versão final" é a que vale. Vídeos em `kifer.saude/<ano-mês>/reels/`. Destaques em `kifer.saude/destaques/`.

## Publicação, como funciona hoje

- Feed às 19h. Colaboradores @souluizakifer e @sounickmartins.
- Eles aprovam o calendário antes da produção e cada arte antes de agendar. O agendamento é feito no sistema deles, não por aqui.
- Nada é publicado nem agendado por causa desta skill. Ela termina na arte salva no GitHub.
