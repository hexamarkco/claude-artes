# Preferências de arte e conteúdo: Kifer Saúde, Luiza e Nick

Valem para os três perfis: @kifer.saude, @souluizakifer e @sounickmartins.
Responda sempre em português.

## Fluxo de aprovação
- Mostrar a prévia de cada arte e a legenda antes de agendar. Só agendar com "aprovado".
- Produzir arte a arte, ou em lotes de 5 quando for pedido, e esperar os ajustes.
- O agendamento é feito pelo CRM da Kifer Saúde, como rascunho seguido de envio para aprovação. O Metricool não é mais usado.
- Antes de propor um tema, conferir a agenda no CRM para não repetir assunto.

## Nível de qualidade (o mais importante)
- A referência de qualidade são as artes da Kifer Saúde em `kifer-saude/dez/` e `kifer-saude/fev/`. Luiza e Nick precisam ter o mesmo nível.
- Tem que parecer feito por um designer profissional, nunca por alguém montando no Canva.
- Erros que deixaram as artes com cara de amadoras:
  - objetos recortados colados num fundo chapado
  - todos os slides no mesmo molde
  - parágrafo pequeno com muito espaço vazio
  - muitos objetos pequenos espalhados
  - texto solto sem hierarquia
- O que funciona:
  - cenas completas, com luz, fumaça e profundidade integradas
  - tipografia limpa com hierarquia forte
  - fundos que alternam de cor entre os slides
  - componentes de informação: cards com ícone, checklist, tabela, passo a passo, números grandes, etiquetas
- A IA gera só a imagem, sem nenhum texto, deixando espaço livre para a tipografia. Tamanho 1088x1360, reduzido para 1080x1350.
- Todo texto é diagramado depois com as fontes reais da marca (Playfair Display e Inter na Luiza), nunca desenhado pela IA. Sempre conferir a ortografia.

## Capas
- Toda capa tem cara de capa de revista: chamativa, criativa, com uma imagem principal forte.
- Na Luiza, toda capa leva a marca d'água @souluizakifer.
- Não repetir a mesma receita de capa. Pode repetir só a cada 10 ou 15 posts.
- Variar de verdade a composição: posição do título, tamanho da figura, cena completa ou objeto.
- Não fugir das referências aprovadas. Variar dentro do clima delas, não trocar de estética.

## Tipografia (vale para os três perfis)
- Luiza: fonte principal Playfair Display, com a família inteira, do regular ao black e do itálico ao negrito. Fonte secundária Inter, também com a família inteira.
- Números sempre alinhados (lining): todos da mesma altura. Os números antigos da Playfair, que sobem e descem (3 e 9 abaixo da linha, 8 acima), são proibidos. Usar o arquivo `PlayfairDisplay-Lining-VF.ttf`, que já vem com os números alinhados.
- Texto que aparece escrito num objeto (caderno, post-it, quadro) tem que parecer escrito de verdade: letra manuscrita em tinta, seguindo a inclinação e as linhas do papel, uma linha de texto por pauta.
- Brincar com a família da fonte: itálico no meio do título, negrito em uma palavra, mistura de pesos. Isso vale para Kifer, Luiza e Nick.

## Elementos fixos da Luiza (marca dela, sempre iguais)
- Marca d'água @souluizakifer: Inter SemiBold, 28 px, espaçamento de 1,5 px, a 64 px das bordas. Creme em fundo escuro, cacau em fundo claro. Fica na capa e no slide final. A posição pode variar, mas a fonte e o tamanho nunca mudam.
- Número de página: Inter SemiBold, 24 px, no formato 02/06, no canto inferior direito, a 64 px das bordas.
- A IA não desenha a marca d'água nem o número de página. Os dois são aplicados depois pelo script `lumarca.py`, para ficarem sempre iguais.
- Slide final padrão em todo post (CTA): "Antes de ir", "Gostou? Então não perde.", com Salva, Comenta e Manda, a fita de marcador terracota e a faixa cacau "Me segue para mais bastidores de mãe e de corretora". Só a frase do Comenta muda conforme o post. Gerado pelo script `lucta.py`.

## Composição
- Processo, igual ao da Kifer: texto, slide final e componentes montados em HTML com as fontes reais e convertidos em imagem pelo `carrossel_render.py`. Na Luiza, o fundo é a cena gerada pela IA, sem texto, cobrindo os slides. A marca d'água e os números de página entram por último, com o `lumarca.py`.
- Gostar de um post não é motivo para copiar. Cada post explora uma ideia nova, bem trabalhada, mas todos precisam parecer do mesmo feed: mesma paleta, mesmas fontes, mesmos elementos fixos.
- Alinhamento rigoroso: todo texto de um slide começa na mesma linha vertical da marca d'água e do número de página (margem de 64 px). Desalinhamento é erro.
- Gerar o fundo já sem texto. Apagar texto depois e corrigir slide por slide estraga as divisas, porque o objeto muda de cor ou fica borrado de um lado.
- Nas divisas: o objeto que atravessa é um só, com a mesma cor, textura e foco dos dois lados. Papel rasgado sempre completo, nunca virando corte reto. Foto em janela de papel rasgado não encosta na borda do slide.
- Deixar livres os cantos de baixo (uns 140 px) para a marca d'água e o número de página.
- Carrossel conectado: gerar os slides 1 a 3 numa imagem panorâmica de 3264x1360 e estender a partir do slide 3 para criar o 4 e o 5. Os objetos atravessam as divisas, e o texto nunca.
- Exemplo aprovado: "Mãe de três e corretora" (07/01). Capa com cena completa, transições fortes e a luminária da mesa atravessando os slides 4 e 5.

## Slides
- Os slides precisam ser contínuos e conectados: um elemento atravessa a divisa entre os slides, não só na capa.
- Objetos grandes, com presença, ligados ao assunto do slide. Nada minúsculo no canto.
- No máximo 1 ou 2 objetos por slide. Nada de chuva de elementos.
- Evitar sempre o mesmo retângulo branco com texto dentro. Variar os layouts.
- Nada de efeito escorrendo ou derretendo no topo.
- Só texto fica enjoativo: cada slide precisa de imagem ou de um componente visual.

## Pessoas
- Nunca gerar o rosto da Luiza do zero. Usar só fotos reais dela, ou editar fotos reais.
- Nick: usar fotos reais editadas. Nunca deixar ele sorrindo, porque não há referência dele sorrindo. Cabelo baixinho com fade lateral.
- Pessoas geradas por IA são sempre genéricas. No perfil da Luiza, evitar criança gerada de frente, porque pode parecer filho dela.

## Tom
- Kifer: educativo e sem confronto com as operadoras ("sou corretora, não sou advogada"). Não citar Tinder. Nunca usar "portabilidade".
- Luiza e Nick: pegada de autoridade, sem tentar vender plano em todo post.
  - Luiza: também é influencer. Rotina de mãe de três, casa, diário de obra, recebidos.
  - Rotina real da Luiza: não toma café. Bebe achocolatado com caramelo de cápsula. Manhã com café da manhã e clientes. Ao meio-dia arruma as crianças e dá almoço, porque elas estudam à tarde. Das 13h às 17h trabalha focada. Às 17h busca na escola e segue até 18h ou 19h. Das 19h às 22h janta e tempo com os filhos, que dormem por volta das 22h ou 23h.
  - Filhos: Laura, Zoe e Oliver. O Oliver começa na escolinha em 2027. Não citar os nomes nas artes sem confirmar.
  - Nick: programador e IA. Criou o CRM e a extensão da Kifer, que podem virar um SaaS para corretores sem precisar da API do WhatsApp. Também mostra a rotina de pai em home office.
- Números da Kifer para usar: +545 vidas, +165 contratos, +3.500 contatos.

## Legenda
- Sem travessão e sem dois-pontos. Escrever "para", nunca "pra". Usar a voz "a gente".
- Estrutura: gancho, 2 a 4 parágrafos curtos, "Chama a Kifer no WhatsApp pelo link da bio" e 3 a 5 hashtags.
- Conferir fatos de saúde e regras da ANS nas fontes oficiais antes de escrever.

## Estilos aprovados
- Kifer: bege com linhas de caderno, terracota e marrom, título pesado com uma palavra em destaque.
- Luiza, estilo B (diário): creme #f6efe4, cacau #3b2a22, rosa #b5574b, sálvia #7d8b6a. Títulos em Playfair Display e texto em Inter, com detalhes manuscritos.
- Nick, estilo A: escuro com laranja #ff5a1f e títulos condensados. Está em revisão porque ele quer testar outras paletas, fontes e estéticas.

## Repositório
- Tudo fica no repositório claude-artes, que antes se chamava kifer-artes. Ele precisa ser público para o CRM conseguir puxar as imagens.
- `kifer-saude/`: artes da Kifer, organizadas por mês (`dez/`, `jan/`, `fev/`) e `destaques/`.
- `luiza-kifer/`: artes da Luiza, organizadas por mês.
- `nick-martins/`: artes do Nick, organizadas por mês. As fotos de referência ficam em `ref/`.
- Só artes aprovadas entram no repositório. Com o tempo, elas viram a referência própria de cada perfil.
