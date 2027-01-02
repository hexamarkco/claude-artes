# Produzir uma arte

Leitura curta, para o ChatGPT, o Codex ou outra IA que recebeu um pedido como "faz a arte de tal coisa". Leia esta página inteira antes de desenhar. Ela manda abrir o resto só quando precisa.

**Quem faz o quê.** O Claude cria a ideia e deixa uma ficha pronta. Você gera as imagens, monta e mostra. A Luiza ou o Nick escolhem a capa. **Você nunca escolhe por eles.**

## O que reprova, antes de tudo

1. **Foto bonita em uma caixa, com título em cima e texto embaixo.** É o erro mais comum. Se dá para trocar a foto por outra e o slide continua igual, não há ideia. Veja [ideia-que-manda.md](references/ideia-que-manda.md).
2. **Capa que serviria para outro assunto.** Papel na mesa, mão com celular, família sorrindo, lâmpada, alvo.
3. **Todos os slides com o mesmo desenho.** Muda a posição, a escala e o enquadramento em cada um.
4. **Slide em que nada é grande.** Um elemento ocupa mais da metade e sangra para fora ou passa para o vizinho.
5. **O que passa da borda e some.** Tem que continuar no slide seguinte, na mesma altura, cor e tamanho. Texto, número e rosto nunca ficam no corte.
6. **Fundo liso, texto e ícone.** Faltou trabalho. E o contrário também cai, elementos demais.
7. **Cor fora da paleta.** Terracota `#872d13`, ferrugem `#b04a24`, coral `#d9774a`, dourado `#e9c27a`, creme `#f2ebe3`, bege `#e6d2ba`, quase branco `#fbf6ef`, marrom `#2e1a11`. Cor chapada. Dourado sem brilho nem degradê.
8. **Ruído, sombra, cartão ou letra em 3D.** A base é 2D lisa.
9. **Texto escrito pelo gerador de imagem.** Peça a imagem sem letras. O texto entra depois, em Sora e Poppins, que estão em `marca/fontes/`.
10. **Fechamento inventado.** O último slide do @kifer.saude é sempre o padrão. Compare com `kifer.saude/2027-03/preventivo-mudou/06.jpg`.

## Caminho

**1. Atualize o repositório e procure a ficha** em [kifer.saude/fichas](../../../kifer.saude/fichas/README.md), pelo tema ou pela data. Confira o [histórico de temas](../../../kifer.saude/TEMAS.md). Se o post já tem arte, avise antes de refazer.

**2a. Com ficha.** Ela já decidiu ideia, texto, posição, escala e o que cruza cada corte. Siga. Não troque a ideia, não reescreva o texto e não acrescente elementos. Gere em **baixa qualidade** só as imagens das três capas, com os pedidos prontos da ficha, e salve em `imagens/` com os nomes indicados. Depois rode:

    python .claude/skills/artes-instagram/scripts/montar_ficha.py kifer.saude/fichas/<tema> capas

Só pede Python com Pillow. Sem conseguir rodar, siga [sem-codigo.md](references/sem-codigo.md) e use as medidas da ficha.

**2b. Sem ficha.** Leia [conceito.md](references/conceito.md) e confira os fatos em fonte oficial ([texto-e-fatos.md](references/texto-e-fatos.md)). Crie **três capas de ideias realmente diferentes**, em baixa qualidade, uma de cada família:

- uma **cena ou pessoa** em situação impossível, engraçada ou reconhecível
- um **objeto ou interface** do dia a dia que faz o mesmo que o assunto faz
- uma ideia de **letra, forma ou número**, em que o próprio texto é o desenho

Trocar só a foto, a cor ou o título não conta como outra ideia. Antes de mostrar, responda para cada uma por que só serve para este tema e o que acontece com ela do slide 2 ao penúltimo. Sem resposta, troque a ideia. Olhe também as capas do mês, para não repetir.

**3. Mostre as três e PARE.** Uma imagem com as capas lado a lado, uma frase para cada ideia e a pergunta "Qual das três?". Pode dizer qual prefere e por quê. Não gere o resto, não salve como final e não siga por falta de resposta. Isso vale também para "faz todas" e "continua". Mostre no máximo dois temas por vez.

**4. Depois da escolha.** Anote a capa escolhida no alto da ficha, com a data. Sem ficha, escreva uma curta pelo [modelo](references/modelo-de-ficha.md) antes de desenhar os outros slides. Gere as imagens que faltam, monte a faixa inteira e corte:

    python .claude/skills/artes-instagram/scripts/montar_ficha.py kifer.saude/fichas/<tema>

Se a imagem ficou torta, pequena ou longe do lugar, mude os números do `montagem.json` e rode de novo. Para desenhar do zero, com navegador, use `scripts/kit.py` ([pipeline.md](references/pipeline.md)).

**5. Abra cada JPG em tamanho real e a tira inteira.** Passe de novo pela lista do que reprova e depois por [revisao.md](references/revisao.md). Corrija antes de mostrar.

**6. Salve no GitHub**, como manda o `AGENTS.md`: a arte em `kifer.saude/<ano-mês>/<tema>/`, com a pasta da ficha copiada em `fonte/`, e o estado no `TEMAS.md` e no `ANDAMENTO.md`. Nada é publicado nem agendado por você.

## Pedidos de ajuste

Mexa só no que pediram. Se a correção vale para outras artes, anote em [correcoes.md](references/correcoes.md).

## Outro perfil

`@souluizakifer` e `@sounickmartins` têm cores e regras próprias, em `references/perfil-*.md`. Leia o arquivo do perfil no lugar dos itens 7 e 10.
