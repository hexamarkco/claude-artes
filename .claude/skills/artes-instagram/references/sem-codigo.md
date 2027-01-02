# Fazer a arte sem executar código

Para uma conversa que só gera imagem e texto. **A fidelidade é menor:** as fontes e a continuidade não saem exatas. Avise isso a quem pediu, em uma frase.

Antes, veja se existe um meio-termo: se o ambiente roda Python, mesmo sem internet, use `scripts/faixa_pillow.py` e envie os arquivos de `marca/` para ele. É melhor do que gerar tudo como imagem.

## Passo a passo

1. Faça o conceito, o texto e a checagem de fatos do mesmo jeito (`conceito.md`, `texto-e-fatos.md`).
2. Veja se o tema tem ficha pronta em `kifer.saude/fichas/`. Se tem, a `base.png` já traz fundo e texto, e basta encaixar as imagens nas medidas do `montagem.json`, em qualquer editor. Se não tem, escreva a **ficha do carrossel**, um bloco por lâmina: fundo com código de cor, desenho, posição, texto exato, tamanho relativo e o que passa para a próxima.
3. Gere **as lâminas em panorâmica**, de duas em duas ou de três em três, e corte. Peça a panorâmica **sem texto**, com o espaço vazio marcado.
4. Coloque o texto por fora, em qualquer editor (Canva, Figma, editor do celular), com Sora e Poppins. As duas são gratuitas no Google Fonts e estão em `marca/fontes/`.
5. Se for obrigatório que o gerador escreva o texto, use frases de até seis palavras, uma por lâmina. Confira **letra por letra**, com acento e cedilha. Errou, gere de novo. Nunca entregue com erro.
6. Tamanho final 1080 x 1350. Se o gerador entregar 1024 x 1536, corte em cima e embaixo, sem esticar.
7. Logo: não peça para o gerador desenhar o símbolo KS nem o do WhatsApp. Ele inventa. Coloque o arquivo de `marca/logos/` por cima.
8. Faça a mesma revisão (`revisao.md`).

## Entregar

Mostre as imagens, a legenda e a ficha. Salve no GitHub se tiver acesso de escrita. Se não tiver, entregue o pacote descrito em "Salvar" no `AGENTS.md`, marcado como **feito sem código, refazer com o kit se quiser qualidade final**.
