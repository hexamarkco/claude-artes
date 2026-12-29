---
name: videos-reels
description: Cria ou altera vídeos e Reels animados dos perfis @kifer.saude, @souluizakifer e @sounickmartins, do pedido curto ao vídeo com som, capa e legenda salvo no GitHub. Leia antes de roteirizar, animar, sonorizar ou exportar, mesmo que o pedido seja só "faz um vídeo sobre tal coisa". Para arte parada, carrossel e story use a skill artes-instagram.
---

# Vídeos e Reels

Ensina a fazer vídeos curtos animados, com ideia própria, no nível dos sete de janeiro de 2027, todos aprovados. Vale para qualquer IA ou pessoa. **Não é um template.** Cada vídeo tem o seu mundo, o seu objeto e o seu movimento.

Quem pede costuma escrever uma frase. Isso basta. **Não peça briefing nem prompt.** Decida o que falta, faça, mostre e diga em uma linha o que decidiu.

## O que muda em relação à arte

Marca, conceito, escrita e checagem de fatos são os mesmos da skill de artes. Leia de lá, porque aqui não se repete:

- [perfil do @kifer.saude](../artes-instagram/references/perfil-kifer-saude.md) (ou o do perfil pedido)
- [conceito](../artes-instagram/references/conceito.md)
- [texto e fatos](../artes-instagram/references/texto-e-fatos.md)
- [aprovados e reprovados](../artes-instagram/references/correcoes.md)

## Do pedido curto ao vídeo pronto

1. **Situe-se.** Traga a versão atual do repositório e leia `ANDAMENTO.md` e o histórico de temas do perfil ([@kifer.saude](../../../kifer.saude/TEMAS.md)), que reúne vídeos e artes.
2. **Assista à régua.** Veja pelo menos três dos sete vídeos de `kifer.saude/2027-01/reels/`. Se não consegue assistir, extraia quadros (`ffmpeg -i video.mp4 -vf fps=2,scale=200:-1,tile=12x5 folha.jpg`) ou gere a folha dos exemplos.
3. **Cheque os fatos** na fonte, hoje. Lista de hospital se confere na busca da operadora e se repete na manhã da postagem.
4. **Ache o mundo do vídeo.** Um lugar ou objeto que se mexe do mesmo jeito que o assunto. Veja [roteiro.md](references/roteiro.md).
5. **Escreva o roteiro e o storyboard** com tempos.
6. **Anime** cena por cena, olhando folhas de quadros. [animacao.md](references/animacao.md).
7. **Ponha o som** preso às ações. [som.md](references/som.md).
8. **Faça a capa própria**, que não corta no feed.
9. **Exporte** e confira. [pipeline.md](references/pipeline.md) e [revisao.md](references/revisao.md). Repita até uma passada inteira sem achar nada.
10. **Legenda** e "Rever antes de publicar".
11. **Salve no GitHub, atualize o histórico de temas e o `ANDAMENTO.md`, e mostre** o vídeo, a capa e a legenda.

## Regras que valem sempre

- **1080 x 1920, 30 quadros por segundo.** De 20 a 28 segundos. Os primeiros tinham 13 e eles pediram "um pouco mais longo".
- **Prende em dois segundos.** A primeira cena já tem pergunta, tensão ou algo estranho se mexendo. Nada de vinheta nem logo na abertura.
- **Funciona sem som e sem narração.** Todo o conteúdo está escrito na tela, em pouco texto.
- **Não precisa de rosto.** Nenhum dos sete usa pessoa filmada.
- **Uma metáfora do começo ao fim.** As cenas acontecem dentro dela.
- **Sempre alguma coisa se mexendo**, com motivo. Texto parado por tempo de ler.
- **Termina com pergunta fácil de responder**, em uma palavra ou número, e a assinatura.
- **Capa própria**, com o essencial entre y 450 e y 1490, para não cortar na grade. Eles cobraram isso.
- **Nada de nome de operadora ou plano na legenda pública** quando houver lista de rede, porque a rede muda por contrato.
- **"Para" em vez de "pra", sem travessão, sem dois pontos, datas com dois dígitos.**

## Estilo de hoje

Os sete vídeos foram aprovados na manhã de 28/12/2026. Depois, no mesmo dia, eles pediram nas artes para **ficar só na paleta da marca** e para tirar **ruído e sombra do 2D**. Então, nos próximos vídeos, evite o verde usado em 12, 19 e 28/01 e use forma lisa no lugar da função `sombra`. Eles não falaram dos vídeos em particular. Se pedirem o jeito antigo, vale o pedido.

## Sem as ferramentas

- Sem `skia`: `scripts/gravar_html.py` grava uma animação feita em HTML.
- Sem executar código, ou só com gerador de vídeo por IA: [sem-codigo.md](references/sem-codigo.md).
- Outro programa (After Effects, CapCut, Remotion, Motion Canvas): use o roteiro, os tempos e a lista de revisão. O resultado manda, não a ferramenta.

## O que tem nesta pasta

| Arquivo | Para quê |
|---|---|
| `references/roteiro.md` | ideia, estrutura, storyboard, texto na tela, narração |
| `references/animacao.md` | movimento, ritmo, transições, técnica |
| `references/som.md` | trilha, efeitos, voz, volume |
| `references/pipeline.md` | dependências, comandos, pastas, exportação, capa |
| `references/sem-codigo.md` | caminho sem execução de código |
| `references/revisao.md` | lista de conferência |
| `scripts/cena.py` | desenho por quadro, capa, exportação |
| `scripts/som.py` | instrumentos, efeitos e mixagem |
| `scripts/narrar.sh` | junta a voz e abaixa a trilha |
| `scripts/gravar_html.py` | plano reserva com navegador |
| `exemplos/` | o código dos sete vídeos aprovados |
