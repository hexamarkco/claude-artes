---
name: artes-instagram
description: Cria ou altera artes de Instagram (carrossel, post, story, capa, design system) dos perfis @kifer.saude, @souluizakifer e @sounickmartins, do pedido curto à arte salva no GitHub. Leia antes de desenhar, gerar imagem ou organizar arquivos de arte, mesmo que o pedido seja só "faz um post sobre tal coisa" ou "continua as artes de abril". Para vídeo e Reels use a skill videos-reels.
---

# Artes de Instagram

Ensina a criar artes com ideia própria, no nível das que o Nick e a Luiza aprovam. Vale para qualquer IA ou pessoa. **Não é um template para a capa nem para o miolo.** O que se repete é o método, a marca, o cuidado e, no perfil @kifer.saude, a última lâmina padrão. O desenho das demais lâminas nasce de novo a cada post.

## Quem faz o quê

| Papel | Quem | O que faz |
|---|---|---|
| **Direção de arte** | Claude | cria a ideia, o texto e o desenho de cada lâmina, em uma [ficha](references/modelo-de-ficha.md). Também pode produzir a arte inteira, quando pedem a ele |
| **Produção** | ChatGPT, Codex ou outra IA | segue a ficha, gera as imagens, monta, mostra três capas e **para** |
| **Escolha** | Luiza ou Nick | escolhem a capa e aprovam a arte. Nenhuma IA escolhe por eles |

**Se você é o produtor, abra agora [PRODUCAO.md](PRODUCAO.md) e siga por lá.** É curto, começa pelo que reprova um layout e diz quando abrir o resto. Sem ficha, você mesmo propõe três capas de ideias diferentes, mostra e para do mesmo jeito. O restante desta página é o caminho completo, da ideia à arte.

Combinado em 01/01/2027: as imagens do GPT são boas, mas a ideia e o layout saíam fracos quando ele decidia tudo sozinho.

Quem pede costuma escrever uma frase, como "faz uma arte sobre carência". Isso basta. **Não peça briefing nem prompt.** Decida o que falta, faça, mostre e diga em uma linha o que decidiu.

## Do pedido curto à arte pronta

1. **Situe-se.** Traga a versão atual do repositório. Leia `ANDAMENTO.md`, na raiz, para saber se a arte já começou, o que espera ok e o que vem depois. Leia também o histórico de temas do perfil ([@kifer.saude](../../../kifer.saude/TEMAS.md)), para não repetir assunto nem ideia de capa.
2. **Descubra o perfil.** Sem indicação, é `@kifer.saude`. Leia o arquivo do perfil:
   - [@kifer.saude](references/perfil-kifer-saude.md)
   - [@souluizakifer](references/perfil-souluizakifer.md)
   - [@sounickmartins](references/perfil-sounickmartins.md)
3. **Veja a régua.** Abra as imagens de três carrosséis aprovados (a lista está em [correcoes.md](references/correcoes.md)) e as capas do mês da nova arte. Você precisa enxergar o nível e o que não pode repetir. Leia também o que foi reprovado.
4. **Cheque os fatos** do tema na fonte oficial, hoje. Veja [texto-e-fatos.md](references/texto-e-fatos.md).
5. **Ache a ideia.** Uma metáfora ou situação que só sirva para este assunto. O caminho está em [conceito.md](references/conceito.md). Pense em três capas de ideias diferentes. O Claude pode seguir com a mais forte quando o pedido é para ele fazer a arte, ou mostrar as três quando a ideia é nova. Se quem vai produzir é outra IA, pare aqui e escreva a [ficha](references/modelo-de-ficha.md), com esboço e base montada, em `<perfil>/fichas/`.
6. **Escreva o roteiro das lâminas**, com o texto final de cada uma, o que aparece e o que passa para a próxima.
7. **Produza os artefatos visuais e monte a faixa inteira.** Use GPT Images (gpt-image) quando uma foto, recorte, objeto ou ilustração editorial enriquecer a ideia; código é a ferramenta de composição, não uma obrigação de desenhar tudo com formas geométricas. Integre imagens e tipografia na mesma cena, componha e corte. Medidas e continuidade em [composicao.md](references/composicao.md), ferramentas e comandos em [pipeline.md](references/pipeline.md), foto e IA em [imagens.md](references/imagens.md). Sem execução de código, [sem-codigo.md](references/sem-codigo.md).
8. **Faça a revisão obrigatória antes de mostrar, salvar como final ou pedir aprovação.** Abra os arquivos exportados de verdade: tira contínua, miniaturas comparadas com três aprovadas e cada JPG em 1080 px. Passe por todos os itens de [revisao.md](references/revisao.md), inclusive riqueza visual, última lâmina padrão, legibilidade, continuidade, fatos e ortografia. Corrija, renderize e revise novamente; não entregue arte com falha conhecida. Saída sem erro não é aprovação visual.
9. **Escreva a legenda** e o "Rever antes de publicar".
10. **Salve no GitHub e atualize o histórico de temas e o `ANDAMENTO.md`**, como manda o `AGENTS.md` da raiz, com o estado certo (aprovado ou aguardando ok).
11. **Mostre.** As lâminas na ordem, a legenda, a ideia em uma frase e o que falta confirmar. Curto.

Perguntar só vale quando a resposta muda a arte e não está em lugar nenhum, como qual hospital ou de quem é a foto. Faça o resto enquanto espera.

**Pedido de vários posts:** mostre primeiro os temas do mês, já anotados no histórico como propostos, e depois do ok produza em lotes de dois a quatro.

**Continuar trabalho parado:** a ficha em `andamento/` diz o que já foi decidido, os fatos já lidos e o rascunho. Comece por ela e confira as fontes de novo.

**Pedido de ajuste:** mexa só no que pediram, na `fonte/` do post, e mantenha o resto. Se a correção serve para outras artes, registre em [correcoes.md](references/correcoes.md) na mesma sessão. Eles já reclamaram de ter que repetir.

## O que vale para os três perfis

- **Slides integrados, sem corte seco sem intenção.** A arte é uma faixa única. O que passa da borda de um slide continua no seguinte.
- **Texto nunca cai em cima do corte** nem some atrás de objeto. O que atravessa é imagem ou elemento gráfico. Palavra decorativa de fundo pode atravessar.
- **Cada post tem uma ideia visual própria.** Trocar foto e texto sobre o mesmo layout não é um post novo.
- **Capa que para o dedo.** Um destaque absurdo, um título curto e poucos elementos, mas visualmente trabalhados. Fundo sólido + texto + ícone simples não é arte pronta. A composição precisa de direção de arte: escala, enquadramento, artefatos com função, recorte e camadas quando fizerem sentido.
- **As lâminas de dentro seguem a capa.** Um elemento manda em cada uma, com conteúdo de verdade.
- **Última lâmina fecha** com um convite claro. Para @kifer.saude, conserve o fechamento padrão aprovado (veja [perfil-kifer-saude.md](references/perfil-kifer-saude.md)); altere apenas os textos e a numeração conforme o tema. Todo elemento tem função.
- **Nunca invente** fato, número, depoimento ou história.
- **"Para" em vez de "pra", sem travessão, sem dois pontos, datas com dois dígitos.**
- **Confira a faixa inteira e cada lâmina sozinha** antes de entregar.

## Liberdade

Fixo: paleta, fontes, logo, legibilidade, continuidade, verdade dos fatos e o fechamento padrão da Kifer Saúde. Livre: todo o resto. Formato da capa, enquadramento, escala, narrativa, tipo de componente, foto ou desenho, humor ou seriedade, número de lâminas.

As medidas e funções desta skill são ponto de partida. Se a ideia pede outra coisa e fica legível e bonita, faça. Eles pedem ousadia e reprovam repetição muito mais do que reprovam risco.

## O que tem nesta pasta

| Arquivo | Para quê |
|---|---|
| `PRODUCAO.md` | leitura curta de quem produz: o que reprova, a parada nas três capas, a montagem |
| `references/modelo-de-ficha.md` | como passar a ideia para outra IA produzir |
| `references/ideia-que-manda.md` | foto em caixa ou ideia que organiza o carrossel, com um caso |
| `references/conceito.md` | da ideia à metáfora, capas e fundos |
| `references/composicao.md` | faixa contínua, hierarquia, tipografia, medidas |
| `references/imagens.md` | foto, desenho em código e IA |
| `references/texto-e-fatos.md` | texto, legenda, fontes oficiais |
| `references/pipeline.md` | ferramentas, comandos, pastas, problemas conhecidos |
| `references/sem-codigo.md` | quando só há gerador de imagem e texto |
| `references/correcoes.md` | aprovados, reprovados, combinados |
| `references/revisao.md` | lista de conferência visual e técnica |
| `references/perfil-*.md` | identidade de cada perfil |
| `scripts/kit.py` | desenha e corta a faixa |
| `scripts/montar_ficha.py` | junta a base da ficha com as imagens geradas, só com Pillow |
| `scripts/faixa_pillow.py` | plano reserva, sem navegador |
| `scripts/conferir.py` | folhas de conferência |
| `scripts/checar_ambiente.py` | diz o que dá para fazer neste ambiente |
| `scripts/meiotom.py` | imagem pequena vira recorte de revista |
| `exemplos/` | quatro carrosséis reais com código |

Fontes, logos e ícones ficam em `marca/`, na raiz do repositório.
