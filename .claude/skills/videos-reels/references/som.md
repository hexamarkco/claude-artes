# Som

Nos sete vídeos, toda a trilha foi **sintetizada por código** (`scripts/som.py`). Não há música de terceiros, então não há direito autoral a resolver nem corte pelo Instagram.

## Como montar

```python
def trilha(S):
    H = [([57, 60, 64, 67], 41), ([58, 62, 65, 69], 43)]      # (acorde, baixo) em notas MIDI
    S.batida(0, 18, H, 112, 'marimba')                        # base de 0 a 18 s
    S.add(S.sino(84), 4.6, .2)                                # efeito no segundo 4,6
    S.add(S.whoosh(.6, 300, 4000), 9.4, .15, -.5)             # vento, à esquerda
```

- **Base:** de 100 a 120 batidas por minuto, leve, com marimba, rhodes, corda ou caixinha. Escolha pelo assunto. Bebê pediu caixinha, noite pediu algo mais baixo.
- **Efeito preso à imagem:** cada batida, porta, carimbo, tecla e placa tem o seu som, no quadro exato. Use as mesmas variáveis de tempo da animação.
- **Silêncio conta.** A base para um instante antes do momento forte.
- **Final** com um acorde que fecha e some em 0,6 s.

Instrumentos: `marimba`, `rhodes`, `corda`, `caixinha`, `sino`, `pad`, `baixo`, `bumbo`, `palma`, `aro`, `choc`. Efeitos: `whoosh`, `pop`, `bip`, `tecla`, `sobe`.

## Volume

`mixar` já nivela. Medido nos sete: de -15,9 a -14,9 LUFS, pico entre -3,4 e -1,9 dBTP, 48 kHz estéreo, AAC 192 kbps. Confira:

```bash
ffmpeg -nostats -i video.mp4 -af loudnorm=print_format=summary -f null -
```

## Voz

```bash
sh .claude/skills/videos-reels/scripts/narrar.sh video.mp4 voz.mp3 saida.mp4 0.2
```

Nivela a voz em -15 LUFS e abaixa a trilha enquanto ela fala. Se a voz ficar mais longa que a cena, ajuste os tempos no topo do gerador. Não acelere a voz. O script foi escrito e testado sem uma narração aprovada, então ouça antes de entregar.

## Se você não consegue ouvir

A maioria das IAs não ouve. Diga isso a eles e peça para escutarem com som antes de aprovar. Confira o que dá para medir: volume, pico, duração, e se há som em cada ação (gere o gráfico com `ffmpeg -i video.mp4 -filter_complex showwavespic=s=1600x300 onda.png`).

## Outras fontes de som

Música da biblioteca do Instagram pode ser colocada por eles no aplicativo, na hora de postar. Faixa de fora só com licença que cubra uso comercial, com o link guardado ao lado. Sem `scipy`, entregue o vídeo mudo e avise.
