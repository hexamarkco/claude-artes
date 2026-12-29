# Divulgação do Instagram no status

Artes em pé, de 1080 x 1920, que a Luiza posta no status do WhatsApp para chamar mais gente para o @kifer.saude. Pedido dela em 29/12/2026, com uma arte toda segunda, quarta e sexta. A mesma arte pode voltar, desde que não seja com frequência.

Só entra no status arte **aprovada** pela Luiza. O registro de quando cada uma foi usada fica fora do repositório.

## Banco

| Nº | Arte | Ideia | Estado |
|---|---|---|---|
| 01 | [Perfil](01-perfil.png) | o @kifer.saude aberto no celular, com capas dos posts | aprovada |
| 02 | [Pesquisa](02-pesquisa.png) | as perguntas que todo mundo faz sobre plano | aprovada |
| 03 | [Enquete](03-enquete.png) | "Você sabe explicar o que é carência?" | aprovada |
| 01 v2 | [Perfil, com os dias](01-perfil-v2.png) | a mesma 01, com "post novo segunda, quarta e sexta" | aguardando ok |
| 04 | [Dedão](04-dedao.png) | o dedão cansado de rolar a tela aperta o botão Seguir | aguardando ok |
| 05 | [Novela](05-novela.png) | TV antiga com novela, capítulo novo toda segunda, quarta e sexta | aguardando ok |
| 06 | [Cacto](06-cacto.png) | cacto pedindo abraço, "carência não é isso aqui" | aguardando ok |
| 07 | [Palavras cruzadas](07-cruzadas.png) | quatro palavras do plano para a pessoa completar | aguardando ok |
| 08 | [Banca](08-banca.png) | banca de jornal com capas de posts já publicados | aguardando ok |
| 09 | [Estetoscópio](09-estetoscopio.png) | o @ desenhado com um estetoscópio | aguardando ok |

## Legendas

- **01** Conteúdo sobre plano de saúde sem complicação 🧡 Segue o @kifer.saude
- **02** Tem dúvida de plano? A resposta está no @kifer.saude 😉
- **03** E aí, sabe ou não sabe? Te explico no @kifer.saude 🧡
- **01 v2** Agora tem post novo toda segunda, quarta e sexta. Segue o @kifer.saude
- **04** Já que o dedo está aí, aproveita e segue o @kifer.saude 😂
- **05** Cenas do próximo capítulo só no @kifer.saude 📺
- **06** Carência de abraço eu não resolvo, mas a do plano eu explico no @kifer.saude 🌵
- **07** Quantas você acertou? Me responde aqui e confere no @kifer.saude ✏️
- **08** Chegou novidade na banca. Passa lá no @kifer.saude
- **09** Tem dúvida de plano de saúde? Manda para o @kifer.saude 🩺

## Regras deste banco

- Cada arte tem ideia e composição próprias. Leia a tabela antes de criar a próxima.
- O símbolo oficial do Instagram vai em cor chapada da marca, solto ou dentro de um círculo. Nunca quadrado dentro de bloco arredondado, e sem o degradê colorido. Correção da Luiza em 24/12/2026.
- Nada de número de seguidores, selo de verificado, preço, prêmio, telefone ou promessa.
- Texto e @ ficam entre 240 e 1680 px de altura. O WhatsApp cobre o topo com o nome e o rodapé com a legenda e a resposta. As artes 01 a 03 são anteriores a esta regra.
- Arte nova entra como "aguardando ok" e só vira "aprovada" com a palavra da Luiza.
- Meta de 12 artes e depois 24, em lotes.

## Código e fontes

- `fonte/artes_01_a_03.py` gera as três primeiras e a 01 v2, com WeasyPrint.
- `fonte/artes_04_a_09.py` gera as demais, com as peças do kit da skill de artes. `fonte/base.py` guarda a folha de 1080 x 1920 e o símbolo do Instagram.
- Tudo desenhado em código, sem imagem de IA nova.
- Palavras cruzadas, respostas: 1 carência, 2 coparticipação, 3 rede, 4 reajuste. Definições de coparticipação, rede e reajuste conferidas em 29/12/2026 na [cartilha da ANS](https://www.gov.br/ans/pt-br/arquivos/assuntos/contratacao-e-troca-de-plano/dicas-de-como-escolher-um-plano-de-saude/cartilha_plano_de_saude.pdf), que também traz os prazos de carência.
