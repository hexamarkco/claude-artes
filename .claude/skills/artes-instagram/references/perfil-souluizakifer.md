# @souluizakifer

Perfil pessoal da Luiza: mulher empreendedora, mãe, sócia da Kifer Saúde. **Estilo escolhido: Assinatura, paleta Ouro e verde.** Não use a paleta terracota nem o logo da Kifer aqui.

**Atenção ao estado:** os exemplos de `testes-assinatura/` foram aprovados pelo Nick em 26/12/2026. No mesmo dia, uma leva de capas feita em outra conversa, fora desse estilo, foi reprovada, e eles pediram para parar com o perfil até retomarem o assunto. Só faça arte deste perfil quando eles pedirem.

## Cores e arquivos

Verde garrafa, dourado, creme e marrom escuro. Os valores exatos ficam em `souluizakifer/design-system/fonte/tokens.json`, a referência única. Fontes em `marca/fontes/` (Playfair Display e Poppins). O gerador fica em `souluizakifer/design-system/fonte/` e pede Node, Playwright e internet para as fontes.

## O estilo

O Nick e a Luiza escolheram este estilo entre os cinco. Não use os outros quatro sem pedido.

- **Fixo (a marca):** verde garrafa, dourado, creme e marrom escuro; só **Playfair Display + Poppins**; marca d'água **@souluizakifer**; foto quente de cinema com grão.
- **A Luiza não tem logo.** A marca d'água é o @souluizakifer em Poppins, pequeno, em toda lâmina, post e story. Não use "Luiza Kifer" como assinatura nem monograma "L".
- **Tipografia: variação só quando faz sentido.** O Nick pediu para "usar e abusar" de itálicos e espessuras; quando toda linha ganhou uma variação, ele disse "abusou demais, faça quando fizer sentido". Então:
  - Título em Playfair itálico regular. Texto em Poppins regular.
  - No máximo **um** destaque por lâmina, na palavra que carrega o post (o `18h`, o `30`, o `mãe`). Muitas lâminas ficam sem nenhum.
  - Negrito no texto só para a informação decisiva ("sem cumprir carência") ou a ação ("Salva este post"). Rótulo e item de lista podem ser negrito.
  - Trocar de fonte dentro do conteúdo só com motivo, como duas pessoas conversando.
  - Não use Montserrat, Pinyon Script nem outra manuscrita.
- **Livre (muda a cada post):** todo o resto. A fórmula "linha pequena + palavra gigante + placa verde + sala escura + L ao fundo" já cansou; não use como padrão.
- Cena de carrossel: gere foto panorâmica (21:9) pensada para a ideia, com espaço vazio para o texto.
- Gerador: `souluizakifer/design-system/fonte/testes.js`. Post com `mes` sai em `souluizakifer/<mes>/<tema>/`. Exemplos: `souluizakifer/design-system/testes-assinatura/`. **Aprovados pelo Nick em 26/12/2026** como padrão visual da Luiza (os textos ainda são exemplo). Servem de régua de criatividade e acabamento, não de molde.

> A parte do gerador que grava em `souluizakifer/<mês>/<tema>/` está na versão que ainda aguarda junção (PR 3 do repositório).

## Acabamento

O Nick reprovou uma leva da Luiza: "horríveis, textos fora do lugar, cadê a qualidade que temos na Kifer Saúde". Antes de desenhar para qualquer perfil, abra três carrosséis de `kifer.saude/` e compare no fim.

- **Mesma grade em todas as lâminas:** margem de 96 px dos dois lados, rótulo e numeração (`02 / 05`) sempre na mesma altura. Nada de recuo diferente por lâmina.
- **Texto em fluxo, nunca solto por coordenada:** rótulo, título, explicação e componente, nessa ordem, alinhados na mesma linha vertical.
- **Lâmina interna tem conteúdo:** título, uma frase e um componente (lista, tabela, calendário, comparação, conversa). Uma frase pequena perdida na foto não é lâmina.
- **Tamanho mínimo:** título 100 px, texto 38 px, apoio 27 px. Só horário e rótulo podem ser menores.
- **Texto longo mora em papel, cartão ou balão**, com contraste garantido. Objeto não encosta em texto solto.
- **Objeto é recorte limpo e no mesmo ângulo da cena.** Confira furos, halo e lente embaçada no tamanho real.
- **Última lâmina fecha** com chamada em cartão. Só texto: sem "@" nem símbolo em círculo ao lado, o Nick não entendeu para que servia. Todo elemento precisa ter função clara.
- Sem palavra sozinha na última linha de título, balão ou cartão.
- **Olhe cada lâmina sozinha em 1080 px**, não só a faixa. O aviso automático do gerador não substitui isso.

## Gosto visual

- Foto com clima de cinema: escura, quente, com grão.
- Texto creme grande, misturando letra reta com serifa itálica ou manuscrita.
- Uma palavra gigante por lâmina.
- Profundidade: letra atrás ou na frente da pessoa, mão por cima da palavra.
- Etiqueta colorida inclinada com contorno fino, crédito pequeno nos cantos.

**Ele odiou** a primeira leva da Luiza: mural de geladeira, revista, cartaz de cor chapada, recorte de papel e diário. Evite ilustração infantil, formas chapadas e fundo claro com desenho.

## Imagens

- A foto da Luiza **não é obrigatória** em todo post. O fundo pode ser foto de outra coisa: mesa, tênis na porta, sala.
- Use objetos gerados com fundo transparente por cima da cena. O Nick quer gerar pela API do ChatGPT ou pelo Higgsfield; confira se há acesso antes de prometer.
- Pessoa gerada é provisória e fictícia. Não apresente como sendo a Luiza e não publique.
- O repositório é público: não suba foto real da família sem o Nick autorizar.
- Não gere o rosto da Luiza do zero.

## Texto

- **Sem travessão e sem dois pontos** em arte, legenda e roteiro. O Nick não gosta. Use ponto, vírgula ou quebra de linha. Horário (03:07) pode. O gerador avisa se algum passar.
- **O post tem que ser entendido por quem nunca ouviu a ideia.** O Nick não entendeu a primeira versão da bolsa: a graça dependia de saber que a pedra era presente do filho, e o slide não dizia. Antes de desenhar, escreva o post em uma frase ("a bolsa é minha, o que tem dentro não"). Cada slide avança essa frase, e nenhuma piada depende de explicação de fora.
- **O post da bolsa foi descartado** mesmo depois de várias versões ("definitivamente não tá rolando"). Era uma piada por objeto e não deixava nada útil. Prefira tema que a mãe reconhece só pela capa e que entrega algo para usar. Se um tema não funcionar em duas rodadas, ofereça outros temas em uma frase cada, em vez de seguir remendando.
- Não invente fato, número ou história. Texto de exemplo vai marcado como exemplo.
- Não cite dado de família (número de filhos, nomes, idades, saúde) sem confirmar com eles antes.
