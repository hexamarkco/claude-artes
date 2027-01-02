# Criar uma arte, do pedido de uma frase à arte pronta

Página única para o ChatGPT, o Codex ou qualquer IA. Leia inteira antes de responder. **Você cria a ideia, o layout e as imagens.** O pedido "faz uma arte sobre tal coisa" já está completo. Não peça briefing.

Uma parada é obrigatória: **mostrar três capas de ideias diferentes e esperar a Luiza ou o Nick escolherem.**

## 0. Veja o que você consegue fazer aqui

Teste nesta ordem e fique no primeiro que funcionar. Não pergunte a ela qual é, e não comente.

| Caso | Como saber | Como trabalhar |
|---|---|---|
| **A** | roda Python e tem a pasta deste repositório, com `marca/fontes/Sora-800.ttf` | scripts desta skill. Qualidade final |
| **B** | roda Python, mas só lê o texto do repositório, ou nem isso | crie a ideia e mostre as três capas pelo gerador de imagem. Para montar, procure nos anexos o `kit-para-chat.zip` e abra. Não está lá? Peça uma vez só, junto com as capas: "anexa aqui o [kit-para-chat.zip](kit-para-chat.zip), ele tem as fontes da marca". Dentro está tudo o que os scripts usam |
| **C** | só gera imagem e texto | siga [sem-codigo.md](references/sem-codigo.md) no passo 5 |

Nunca troque a Sora por outra fonte sem avisar.

## 1. Situe-se, em dois minutos

- O tema já saiu? Veja [TEMAS.md](../../../kifer.saude/TEMAS.md). Não repita assunto nem ideia de capa.
- Fatos de plano ou saúde, só com fonte oficial aberta hoje. Sem fonte, a frase sai. Escreva os quatro ou cinco fatos que a pessoa precisa saber. **O desenho nasce deles.**
- Olhe as imagens [aprovadas.jpg](references/aprovadas.jpg) e [composicoes.jpg](references/composicoes.jpg), se conseguir abrir. É o nível esperado.

## 2. Ache a ideia

Não comece pela imagem. Comece por uma frase que você diria a um amigo. "Dependendo do contrato, a conta do mês tem um teto." Depois passe o tema por estas seis portas e escreva **duas ideias por porta, doze no total**. As primeiras costumam ser as que todo mundo teria.

| Porta | Pergunta | Já funcionou assim |
|---|---|---|
| **Ao pé da letra** | que palavra do tema tem outro sentido, e o que acontece se eu levar a sério? | teto da conta virou teto de verdade, e uma girafa bate a cabeça nele |
| **Cena confessável** | o que a pessoa faz em casa e não conta? | a gaveta de remédios com carregador velho e xarope sem data |
| **Formato emprestado** | que coisa do dia a dia já organiza informação assim? | doação de sangue como aplicativo de namoro. Hábitos de saúde como bingo |
| **O dado é o desenho** | o número, a lista ou a resposta tem forma? | sessões sem limite viraram um infinito com as sessões andando nele |
| **Frase que já existe** | que ditado, meme ou fala de família encaixa? | "quando a vida te dá limões", com um limão a mais por slide |
| **Rosto e emoção** | quem vive isso, e o que sente na hora? | "Você cuida do negócio. E quem cuida de você?" |

Corte as doze com quatro perguntas. Uma resposta "não" elimina.

1. **Troca:** com outro assunto no lugar, a ideia quebra? Se ainda serve, é genérica.
2. **Verbo:** o objeto **faz** alguma coisa do começo ao fim? Estica, sobe, enche, abre, acumula, encolhe, escapa. Objeto parado vira enfeite.
3. **Sorriso:** alguém reconhece, ri ou estranha antes de ler o resto?
4. **Novidade:** não está nas capas do histórico nem é a imagem de banco do assunto (médico sorrindo, estetoscópio na mesa, família no sofá, mão com celular)?

O raciocínio por trás de cada aprovada, e dois antes e depois, estão em [como-pensamos.md](references/como-pensamos.md). Leia se as doze parecerem fracas.

## 3. Três capas, e pare

Fique com três ideias **de portas diferentes**. Trocar só a foto, a cor ou o título não é outra ideia. Para cada uma, escreva antes de desenhar:

> **Ideia** em uma frase. **Verbo.** **Título** de até seis palavras. **O que é gigante** e por onde sai da tela. **O que acontece do slide 2 ao penúltimo**, em uma linha.

Não conseguiu escrever a última linha? A ideia só dá capa. Troque.

### Acabamento, antes de mostrar

Ideia forte com título e imagem ainda **não é capa pronta**. Olhe o [antes e depois](references/acabamento.jpg). É a mesma foto, e só a da direita parece da Kifer.

**Sempre:** a assinatura da marca, **símbolo KS oficial e "Kifer Saúde"**, pequena e legível, já na capa. `marca(f, x, y)` escolhe a cor pelo fundo. O símbolo sai do arquivo `marca/logos/kifer-ks.svg`, nunca do gerador de imagem. O canto muda de post para post.

**Mais dois ou três detalhes**, escolhidos pela ideia, e diferentes do post anterior:

| Detalhe | Quando ajuda | Função |
|---|---|---|
| Selo com ícone, de duas a quatro palavras | o título é brincadeira e falta dizer o assunto | `rotulo` |
| Título em dois pesos ou duas cores | o título tem uma virada, e ela vai no peso 800 | `f.texto` com 300 e 800 |
| Frase manuscrita, até cinco palavras | há uma segunda voz, um comentário ou um aparte | `recado` |
| Seta ou chamada para arrastar, com palavra do assunto | algo continua no slide 2 | `recado(seta='d')`, `arraste` |
| Ícones do assunto, grandes, cortados, quase da cor do fundo | fundo liso e vazio | `textura_icones` |
| KS gigante e cortada, só como textura | fundo calmo, e nenhum post vizinho usou | `ks_textura` |

Regras para não virar enfeite: cada detalhe **diz ou aponta** alguma coisa. Uma seta cai em cima do que comenta. Um detalhe por canto, e um canto livre. Nada disputa com o título. Se tirar um e não fizer falta, tire. Eles já reclamaram de tela cheia e da KS repetida demais.

**Capa que é foto ou cena inteira:**

1. Ao pedir a imagem, reserve os lugares. "Parede lisa e vazia no terço de cima, e o canto inferior esquerdo sem objetos."
2. Ponha a assinatura e o selo na parte mais calma, parede, céu, tecido, chão. Nunca sobre rosto, mão ou estampa. `marca` avisa quando o fundo está agitado.
3. Melhor ainda, deixe um detalhe **morar na cena**. A marca como etiqueta na roupa, o selo como placa na parede, o recado como bilhete no objeto.
4. Não há canto calmo? Afaste o enquadramento ou use `veu`, que escurece de leve um lado da foto. Faixa de cor com texto embaixo da foto foi reprovada.

Agora passe pela autocrítica do passo 6 e mostre as três, em baixa qualidade e lado a lado, com uma frase para cada e a pergunta "Qual das três?". Diga qual prefere e por quê. **Pare aqui.** Nada de gerar o resto, mesmo que o pedido seja "faz todas" ou que ninguém responda. No máximo dois temas por vez.

## 4. Desenhe a faixa antes de gerar imagem

Depois da escolha. O carrossel é **um desenho só**, de N x 1080 por 1350, cortado no fim. De 5 a 7 slides. Preencha esta tabela, para você mesmo:

| Slide | O fato, em até 25 palavras | O que o objeto faz aqui | O que é gigante, e quanto ocupa | Onde o texto mora | O que cruza o corte |
|---|---|---|---|---|---|

Regras que fazem o layout ficar bom:

- **O texto mora no desenho**, no vão da curva, na etiqueta, dentro da gaveta, no papel. Evite título em cima, figura embaixo.
- **A escala muda.** Um slide com o objeto sangrando pelos dois lados, outro só com um detalhe dele, outro quase vazio com uma frase enorme.
- **O conteúdo escolhe a forma.** Comparação vira barra na proporção real. Lista vira etiquetas. Passo a passo vira caminho. Prazo vira número de 400 px. Cartão branco com ícones, no máximo em um slide.
- **Fundo muda de cor** pela paleta e leva um detalhe tom sobre tom.
- **Quando o assunto fica sério, o desenho se acalma.** Emergência, direito e dinheiro não levam piada.
- **Do slide 2 em diante,** numeração `02 / 06` no alto à direita, com `f.pagina(2, cor)`. Os detalhes da capa podem voltar, um por slide.
- **Último slide:** o fechamento padrão, igual a `kifer.saude/2027-03/preventivo-mudou/06.jpg`. Só os textos mudam.

Monte a faixa com blocos no lugar das imagens. Os gestos de [gestos.py](scripts/gestos.py) já resolvem escala, sangria e continuidade: esticar, encher, medir, acumular, aproximar, abrir, virar letra, desenrolar. **São verbos para adaptar ao seu objeto, não modelos para preencher.** Se dois posts seguidos usam o mesmo gesto, troque.

**O teste que decide:** olhe a faixa com os blocos cinza, pequena. Se ela não chama atenção sem as imagens, refaça o desenho. Imagem bonita não salva.

## 5. Imagens e montagem

- Gere só o que o código não desenha bem: pessoa, bicho, comida, tecido, objeto com jeito. **Uma a quatro por carrossel.** Gráfico, seta, papel, barra e ícone saem do código.
- **Sem letras e sem logo na imagem.** Objeto solto, já com **fundo transparente**. Escolha um estilo, ilustração plana ou foto, e fique nele até o fim.
- Pedido que funciona: o que é, ângulo, para onde olha, onde encosta ou é cortado, as cores em código, "cores chapadas, sem sombra, sem textura, sem texto, fundo transparente". Diga também o que **não** desenhar.
- O que toca outra coisa tem que tocar de verdade. Pé no chão, mão no objeto, bicho apoiado.
- No caso A ou B, encaixe com `figura()` e salve com `f.salvar()`. Com navegador, o `kit.py` dá acabamento melhor ([pipeline.md](references/pipeline.md)).

## 6. Autocrítica, antes de mostrar qualquer coisa

Abra cada imagem em tamanho real e a faixa inteira em miniatura. Escreva uma nota de 0 a 10 **com o motivo** para cada linha. Abaixo de 8, refaça e dê nota de novo. Não mostre as notas, mostre a arte melhor.

1. **Ideia:** dá para entender o assunto com o título tampado?
2. **Escala:** em cada slide, algo ocupa mais da metade ou sangra?
3. **Variedade:** tampe os textos. Há pelo menos quatro desenhos de slide diferentes?
4. **Continuidade:** tudo o que sai de um slide entra no outro, na mesma altura, cor e tamanho? Nenhuma letra no corte?
5. **Leitura:** no tamanho de um polegar, a capa se lê? Texto de 32 px para cima, sem palavra sozinha na última linha, sem encostar em nada?
6. **Marca:** a assinatura KS e Kifer Saúde está na capa, legível no tamanho de um polegar e vinda do arquivo oficial? Há dois ou três detalhes de acabamento, e cada um tem função?
7. **Cor e letra:** só a paleta, cor chapada, Sora e Poppins, sem sombra, sem ruído, sem dourado metálico?
8. **Verdade:** cada frase tem fonte, e nada promete o que o plano pode negar?
9. **Texto:** "para", sem travessão, sem dois pontos, datas com dois dígitos?

Paleta: terracota `#872d13`, ferrugem `#b04a24`, coral `#d9774a`, dourado `#e9c27a`, pêssego `#f0cfc0`, bege `#e6d2ba`, creme `#f2ebe3`, quase branco `#fbf6ef`, marrom `#2e1a11`.

**Reprovação certa:** capa sem a marca, ou só com título e imagem. Foto em caixa com título em cima e texto embaixo. Todos os slides com o mesmo desenho. Capa que serviria para outro assunto. Fundo liso com texto e ícone. Cartão ou letra em 3D. Elementos demais.

## 7. Entregue e salve

Mostre os slides na ordem, a legenda e a ideia em uma frase. Curto. Depois salve no GitHub como manda o [AGENTS.md](../../../AGENTS.md): arte em `kifer.saude/<ano-mês>/<tema>/`, código e imagens em `fonte/`, estado no `TEMAS.md` e no `ANDAMENTO.md`. Você nunca publica nem agenda.

Pediram ajuste? Mexa só naquilo. Se vale para as próximas, anote em [correcoes.md](references/correcoes.md).

Outro perfil (`@souluizakifer`, `@sounickmartins`) tem cores e regras próprias em `references/perfil-*.md`.
