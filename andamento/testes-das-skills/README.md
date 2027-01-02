# Testes das skills

## Acabamento da capa, 01/01/2027

[acabamento_da_capa.py](acabamento_da_capa.py) aplica a marca e três detalhes em uma cópia da capa B da Consulta de pijama, com a mesma foto. O resultado é o [antes e depois](../../.claude/skills/artes-instagram/references/acabamento.jpg). O que o teste pegou: a seta apontava para a cadeira vazia e passou a apontar para a cama, e a KS de fundo estava forte demais e foi clareada.

## Quem dorme na poltrona?, 01/01/2027

Feito antes da regra da assinatura na capa. Se virar post, a capa precisa da marca e do acabamento.

Feito a partir de "faz uma arte sobre quem pode dormir na poltrona do hospital", seguindo só o [CRIAR.md](../../.claude/skills/artes-instagram/CRIAR.md) e usando **só o kit-para-chat.zip**, sem o resto do repositório. Nenhuma imagem de IA foi gerada.

![As três capas](quem-dorme-na-poltrona/tres-capas.jpg)

| Capa | Porta | Verbo |
|---|---|---|
| Dormir torto é direito | cena confessável | reclina |
| Quem dorme na poltrona? | formato emprestado, cartão de embarque | embarca |
| Puxa uma cadeira | frase que já existe | acumula |

A segunda foi montada inteira **só para testar**. A escolha continua sendo deles.

![A faixa](quem-dorme-na-poltrona/tira.jpg)

O que a autocrítica pegou, e o que mudou:

- "Puxa uma cadeira" não dizia o assunto com o desenho. Ganhou a linha "No hospital, ela é sua por lei".
- O slide 5 estava vazio embaixo e mandava procurar a ouvidoria sem fonte. Saiu a frase, e o carimbo cresceu.
- Palavra sozinha na última linha em três textos. Agora `paragrafo()` evita isso sozinho.
- Placa girada com borda serrilhada. Corrigido em `gestos.py`.

Fontes, lidas em 01/01/2027: criança e adolescente, [Lei 8.069, artigo 12](https://www.planalto.gov.br/ccivil_03/leis/l8069.htm). Pessoa idosa, [Lei 10.741, artigos 1º e 16](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.741.htm). Pessoa com deficiência, [Lei 13.146, artigo 22](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm). Mulher, [Lei 14.737/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14737.htm). Antes de publicar, acrescente na legenda as exceções de centro cirúrgico e UTI da Lei 14.737. Quem paga a diária e a refeição do acompanhante não foi conferido e não está no post.

Limite: quem testou foi a mesma IA que escreveu a skill. **Não foi testado dentro do ChatGPT.**

## Duas peças de 29/12/2026

Duas peças feitas do zero, em uma cópia nova do repositório, a partir de um pedido de uma frase, para provar que as skills bastam. **Não são posts aprovados nem agendados.** Se eles gostarem, podem virar.

| Peça | Pedido | Resultado |
|---|---|---|
| [cola-da-consulta](cola-da-consulta/) | "faz uma arte sobre levar dúvidas para a consulta" | cinco lâminas, 2D liso, sem imagem de IA |
| [soneca-do-check-up](soneca-do-check-up/) | "faz um vídeo sobre adiar o check-up" | 22,4 s, com trilha e capa |

O que o teste mostrou, e já foi corrigido nas skills:

- Manuscrita em dobra de papel saía do papel. O kit ganhou a função `plano`, que deita o texto junto com a superfície.
- O comando para baixar só parte do repositório deixava de fora as artes usadas como régua. Agora inclui.
- Na primeira passada apareceram palavra sozinha na linha, texto encostando no papel, botão escondido atrás do relógio e letras "z" em cima do título. Todos foram achados pela lista de revisão. É assim que ela deve ser usada, com o arquivo aberto.

Limites: quem testou foi a mesma IA que escreveu as skills, no ambiente dela. **Não foi testado dentro do ChatGPT nem do Codex.** O som foi medido, não ouvido.
