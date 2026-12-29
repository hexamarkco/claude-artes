# Divulgação do Instagram no status

Artes em pé, de 1080 x 1920, que a Luiza posta no status do WhatsApp para chamar mais gente para o @kifer.saude. Pedido dela em 29/12/2026, com uma arte toda segunda, quarta e sexta. A mesma arte pode voltar, desde que não seja com frequência.

Só entra no status arte **aprovada** pela Luiza. O registro de quando cada uma foi usada fica fora do repositório.

## Banco

| Nº | Arte | Ideia | Estado |
|---|---|---|---|
| 01 | [Perfil](01-perfil.png) | o @kifer.saude aberto no celular, com capas dos posts | aprovada |
| 02 | [Pesquisa](02-pesquisa.png) | as perguntas que todo mundo faz sobre plano | aprovada |
| 03 | [Enquete](03-enquete.png) | "Você sabe explicar o que é carência?" | aprovada |
| 01 v2 | [Perfil, com os dias](01-perfil-v2.png) | a mesma 01, com "post novo segunda, quarta e sexta" e sem os botões do Instagram | aguardando ok |
| 05 | [Novela](05-novela.png) | TV antiga com novela, capítulo novo segunda, quarta e sexta | aguardando ok |
| 06 | [Cacto](06-cacto.png) | trocadilho, cacto pedindo abraço, "carência não é isso aqui" | aguardando ok |
| 07 | [Que palavra é essa?](07-que-palavra.png) | faltam duas letras em "reajuste", para responder no próprio status | aguardando ok |
| 08 | [Banca](08-banca.png) | banca de jornal com duas capas de posts já publicados | aguardando ok |
| 09 | [Estetoscópio](09-estetoscopio.png) | trocadilho com o @, desenhado com um estetoscópio que escuta a dúvida | aguardando ok |
| 10 | [Copa](10-copa.png) | trocadilho, "Copa-rticipação não dá taça para ninguém" | aguardando ok |

### Fora do banco

| Nº | Arte | O que houve |
|---|---|---|
| 04 | [Dedão](04-dedao.png) | recusada pela Luiza em 29/12/2026. No status ninguém rola a tela nem toca em botão |
| 07, 1ª versão | [Palavras cruzadas](07-cruzadas.png) | trocada, tinha coisa demais para ler em poucos segundos |

## Legendas

- **01** Conteúdo sobre plano de saúde sem complicação 🧡 Segue o @kifer.saude
- **02** Tem dúvida de plano? A resposta está no @kifer.saude 😉
- **03** E aí, sabe ou não sabe? Te explico no @kifer.saude 🧡
- **01 v2** Agora tem post novo toda segunda, quarta e sexta. Segue lá. instagram.com/kifer.saude
- **05** O próximo capítulo já tem dia para sair 📺 instagram.com/kifer.saude
- **06** Carência de abraço eu não resolvo, mas a do plano eu explico 🌵 instagram.com/kifer.saude
- **07** Descobriu? Me responde aqui 👇 A explicação está em instagram.com/kifer.saude
- **08** Chegou novidade na banca. Passa lá. instagram.com/kifer.saude
- **09** Qual é a sua dúvida sobre plano de saúde? Me responde aqui 🩺 instagram.com/kifer.saude
- **10** Você sabe se o seu plano tem coparticipação? Me responde aqui 🏆 instagram.com/kifer.saude

O endereço vai na legenda porque a imagem não abre link. Conferir na primeira postagem se ele aparece clicável.

## Regras deste banco

- **É status de WhatsApp**, lembrete da Luiza em 29/12/2026. A imagem passa sozinha em poucos segundos. Uma ideia só, frase curta, letra grande. Nada de rolar, arrastar, tocar em botão ou "Seguir". O que a pessoa pode fazer ali é responder ao status.
- A Luiza gostou da linha dos trocadilhos com palavras do plano. Seguir por aí.
- Cada arte tem ideia e composição próprias. Leia a tabela antes de criar a próxima.
- O símbolo oficial do Instagram vai em cor chapada da marca, solto ou dentro de um círculo. Nunca quadrado dentro de bloco arredondado, e sem o degradê colorido. Correção da Luiza em 24/12/2026.
- Nada de número de seguidores, selo de verificado, preço, prêmio, telefone ou promessa.
- Texto e @ ficam entre 240 e 1680 px de altura. O WhatsApp cobre o topo com o nome e o rodapé com a legenda e a resposta. As artes 01 a 03 são anteriores a esta regra.
- Arte nova entra como "aguardando ok" e só vira "aprovada" com a palavra da Luiza.
- Meta de 12 artes e depois 24, em lotes.

## Código e fontes

- `fonte/artes_01_a_03.py` gera as três primeiras e a 01 v2, com WeasyPrint.
- `fonte/artes_04_a_10.py` gera as demais, com as peças do kit da skill de artes. `fonte/base.py` guarda a folha de 1080 x 1920 e o símbolo do Instagram.
- Tudo desenhado em código, sem imagem de IA nova.
- A 07 é "reajuste". Definições de coparticipação e reajuste conferidas em 29/12/2026 na [cartilha da ANS](https://www.gov.br/ans/pt-br/arquivos/assuntos/contratacao-e-troca-de-plano/dicas-de-como-escolher-um-plano-de-saude/cartilha_plano_de_saude.pdf), que também traz os prazos de carência.
