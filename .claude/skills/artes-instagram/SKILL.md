---
name: artes-instagram
description: Preferências do Nick para criar ou alterar qualquer arte de Instagram (carrossel, post, story, capa, design system) dos perfis kifer.saude, souluizakifer e sounickmartins. Leia antes de desenhar, gerar imagem ou organizar arquivos de arte, mesmo que o pedido seja curto, como "faz um post da Luiza".
---

# Artes de Instagram: preferências do Nick

Quando o Nick corrigir uma arte ou disser uma preferência nova, acrescente aqui na mesma sessão. Ele já reclamou de ter que repetir.

## Vale para os três perfis

- **Slides integrados, sem corte seco.** Desenhe o carrossel como uma faixa única (6 lâminas = 6480 x 1350) e só depois corte. Em cada corte, alguma coisa passa de um slide para o outro: foto, objeto, faixa, letra ou forma.
- **Texto nunca cai em cima do corte** nem some atrás de objeto. O que atravessa é imagem ou elemento gráfico. Palavra decorativa de fundo pode atravessar.
- **Confira a faixa inteira lado a lado** e cada lâmina sozinha antes de entregar.

## Perfis

| Perfil | Quem é |
|---|---|
| `kifer.saude` | Kifer Saúde, planos de saúde. Siga o visual das artes que já estão na pasta |
| `souluizakifer` | Luiza: mulher empreendedora, mãe, sócia da Kifer Saúde. **Estilo escolhido: Assinatura, paleta Ouro e verde** (veja abaixo) |
| `sounickmartins` | Nick. Ainda sem design system |

## Estilo da Luiza: Assinatura, Ouro e verde

O Nick e a Luiza escolheram este estilo entre os cinco. Não use os outros quatro sem pedido.

- Cena escura e quente que atravessa vários slides: gere foto panorâmica (21:9), com o terço de cima vazio para o título.
- "L" caligráfico dourado na capa e "Kifer" em caligrafia, bem apagado, cruzando o meio do carrossel.
- Linha curta em Montserrat caixa alta + uma palavra enorme em Playfair Display itálico + placa verde com uma frase curta.
- Créditos pequenos nos cantos de cima. Objetos com fundo transparente em cima dos cortes.
- Gerador e exemplos: `souluizakifer/design-system/fonte/testes.js` (avisa quando texto encosta em objeto ou sai da margem) e `souluizakifer/design-system/testes-assinatura/`.

## Gosto visual (referências que o Nick mandou para a Luiza)

- Foto com clima de cinema: escura, quente, com grão.
- Texto creme grande, misturando letra reta com serifa itálica ou manuscrita.
- Uma palavra gigante por lâmina.
- Profundidade: letra atrás ou na frente da pessoa, mão por cima da palavra.
- Etiqueta colorida inclinada com contorno fino, crédito pequeno nos cantos, assinatura, monograma.

**Ele odiou** a primeira leva da Luiza: mural de geladeira, revista, cartaz de cor chapada, recorte de papel e diário. Evite ilustração infantil, formas chapadas e fundo claro com desenho.

## Imagens

- A foto da Luiza **não é obrigatória** em todo post. O fundo pode ser foto de outra coisa: mesa, tênis na porta, sala.
- Use objetos gerados com fundo transparente por cima da cena. O Nick quer gerar pela API do ChatGPT ou pelo Higgsfield; confira se há acesso antes de prometer.
- Pessoa gerada é provisória e fictícia. Não apresente como sendo a Luiza e não publique.
- O repositório é público: não suba foto real da família sem o Nick autorizar.

## Texto

- Não invente fato, número ou história. Texto de exemplo vai marcado como exemplo.
- **A confirmar:** o Nick falou em quatro filhos, e um post dele no CRM fala em três. Pergunte antes de publicar; até lá, não cite o número.

## Arquivos

- `<perfil>/<ano-mês>/<tema>/01.jpg`, pelo mês de publicação. Detalhes no `README.md` da raiz.
- Carrossel: 1080 x 1350, JPG.
- Para gerar uma faixa contínua, parta de `souluizakifer/design-system/fonte/`.
