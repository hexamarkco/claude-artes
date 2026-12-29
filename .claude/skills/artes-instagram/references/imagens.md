# Imagens: foto, ilustração e IA

## Escolha pela qualidade visual, não pela ferramenta

- **Código (HTML, CSS, SVG, Pillow):** montar a composição, geometria quando fizer sentido, números, gráficos, tipografia, componentes, medidas e cortes. Não tente reproduzir todo objeto complexo como formas simples só porque pode desenhar em código.
- **GPT Images (gpt-image):** criar fotos, ilustrações, recortes, objetos, colagens e detalhes editoriais originais quando a ideia pede riqueza visual. Gere o elemento sem texto, faça a curadoria e importe o arquivo na faixa. Planeje a posição, a escala e como ele interage com a tipografia e atravessa as bordas.
- **Foto real:** use material fornecido ou autorizado, ou material com licença adequada. O repositório é público; fotos de pessoas da Kifer entram somente com autorização.
- **Híbrido é uma escolha normal:** a base 2D e a identidade ficam no layout. Um objeto fotográfico ou ilustrado pode viver nessa cena. Não acrescente ícones e ornamentos aleatórios para disfarçar um design pobre; cada detalhe precisa ajudar a narrativa. Se a prévia parece "fundo sólido + texto + formas", reabra as referências aprovadas e reprojete o conceito antes de entregar.

## Gerar com IA

- **Crédito é limitado.** Primeiro uma versão pequena e em baixa qualidade, para eles verem a ideia. Só depois do ok a versão final, em alta. Uma geração por ideia, não dez.
- **Peça sem texto nenhum.** Letra gerada sai errada. O texto entra depois, com as fontes da marca.
- **Diga onde fica o espaço vazio** para o texto.
- **Objeto solto: peça já com fundo transparente** na própria geração. Recortar depois deixa halo.
- **Diga a paleta em palavras e em código:** terracota `#872d13`, dourado chapado `#e9c27a`, creme `#f2ebe3`, marrom `#2e1a11`.
- Para ilustração plana, peça cor chapada, sem sombra, sem textura ou brilho artificial. Para foto, peça iluminação e detalhe naturais; a base gráfica continua 2D. Para 3D, um objeto isolado só quando o conceito pedir.
- Pessoa gerada é genérica. Nunca o rosto da Luiza ou do Nick inventado. Confira mãos, dedos, dentes, óculos e orelhas em tamanho real. Uma mão mal gerada já reprovou uma capa inteira.
- Sem personagem, marca ou jogo de terceiros, mesmo que o assunto do momento seja esse.
- Não faça o objeto da IA com o título colado em cima. Três capas assim foram reprovadas de uma vez. A imagem precisa fazer parte da cena.

### Modelo de pedido

> Ilustração plana 2D de [objeto ou cena], vista de [ângulo], ocupando [onde], com espaço vazio em [onde] para texto. Cores chapadas terracota #872d13, dourado #e9c27a, creme #f2ebe3 e marrom #2e1a11. Sem texto, sem letras, sem logotipo, sem sombra, sem textura. Fundo transparente. Proporção [2:3, 3:2 ou 1:1].

> Fotografia realista de [pessoa genérica e situação], luz quente de fim de tarde, emoção de [qual], ambiente brasileiro, tons de terracota e madeira, espaço vazio em [onde]. Sem texto.

### Cena que atravessa slides

Gere uma panorâmica e corte você mesmo. Nunca gere slide por slide esperando que as bordas batam. Se o gerador não faz panorâmica larga o bastante, gere duas ou três lâminas de uma vez e feche o resto com cor chapada, passando de uma para a outra com um elemento desenhado em código. O registro de um teste antigo é 3264 x 1360 para três lâminas.

### Imagem pequena ou com cara de IA

Em março, imagens pequenas foram tratadas como recorte de revista em meio-tom (pontos), e a mão com o cartão foi aprovada assim. O tratamento está em `scripts/meiotom.py`. Ele dá textura e borda de papel, então **não combina com a base lisa de hoje**. Fica guardado para quando a ideia pedir colagem.

## Ferramentas já usadas

- Imagem de IA: GPT Images (modelo gpt-image) quando disponível; anteriormente chamado pelo Figma. Se um gerador recusar ou o limite acabar, não procure jeito de contornar. Volte para o desenho em código.
- 3D: Blender pelo Python (`pip install bpy`), sem custo, para o urso, a notinha e outros objetos únicos. Os arquivos dessas cenas não estão no repositório.
- Foto de pessoa: fotos do site da Kifer. Não estão no repositório, porque a licença delas não está registrada. Peça ou use uma foto com licença livre, e guarde o link da licença junto da fonte do post.
