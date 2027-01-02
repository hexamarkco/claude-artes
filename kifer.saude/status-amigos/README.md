# Status para os amigos postarem

Artes em pé, de 1080 x 1920, para amigos e conhecidos postarem no status deles e indicarem a Luiza. Pedido de 27/12/2026, em duas levas.

**As oito aguardam o ok da Luiza.** Guardar aqui não é aprovação, e nenhuma deve ser enviada antes da palavra dela.

| Nº | Arte | Ideia | Para quem | Estado |
|---|---|---|---|---|
| 01 | [Fala com a Luiza](01-fala-com-a-luiza.jpg) | foto da Luiza com rabisco de "essa aqui!" | qualquer amigo | aguardando ok |
| 02 | [Quem vai no seu plano?](02-quem-vai-no-seu-plano.jpg) | família marcada na foto | quem tem família | aguardando ok |
| 03 | [Para quem tem MEI](03-para-quem-tem-mei.jpg) | vitrine de lojinha, plano da família pelo CNPJ | quem empreende | aguardando ok |
| 04 | [Indicação do dia](04-indicacao-do-dia.jpg) | letreiro de boteco | quem não quer cara de propaganda | aguardando ok |
| 05 | [Família embaixo do CNPJ](05-familia-embaixo-do-cnpj.jpg) | guarda-sol e chinelos da família | quem tem MEI ou empresa | aguardando ok |
| 06 | [Grupo da família](06-grupo-da-familia.jpg) | conversa de grupo, "Eu conheço!" | qualquer amigo | aguardando ok |
| 07 | [Letra miúda](07-letra-miuda.jpg) | exame de vista com lupa | quem acha plano complicado | aguardando ok |
| 08 | [Figurinha rara](08-figurinha-rara.jpg) | álbum com a figurinha que faltava | o amigo brincalhão | aguardando ok |

## Legenda

Serve para as oito. O amigo cola junto com o link do WhatsApp da Luiza.

- Precisa de plano de saúde? Fala com a Luiza Kifer e diz que fui eu que indiquei 😉

## Cuidados

- "Costuma sair mais barato", nas 03 e 05, foi pedido dos dois em 27/12/2026. Fica sempre com "costuma", sem número, porque não vale para todo caso.
- O telefone impresso é o de atendimento, o mesmo que está público no site da Kifer. Ele aparece só nas imagens, e não no código nem nos textos. As artes de indicação de 08/12/2026 têm um número antigo e não devem ser usadas.
- As famílias das fotos são imagens ilustrativas do site, não clientes.

## Código

Na pasta `fonte/`. `marca_kifer.py` busca fontes, logos e ícones em `marca/`. Precisa de weasyprint, pymupdf e Pillow e numpy. Para gerar em outro lugar, indique a pasta em `KIFER_SAIDA`.

`artes_01_a_04.py` e `artes_05_a_08.py` leem as fotos da pasta indicada em `KIFER_FOTOS` e o telefone de `KIFER_ZAP`. As fotos são do site da Kifer e não ficam no repositório.
