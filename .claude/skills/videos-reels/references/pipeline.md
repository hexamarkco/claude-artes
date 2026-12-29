# Pipeline técnico

## Dependências

```bash
python -m pip install numpy scipy pillow skia-python uharfbuzz
```

E o `ffmpeg` no sistema. No Linux sem tela, o skia pede as bibliotecas `libegl1`, `libgl1` e `libgles2`. Confira tudo com `python .claude/skills/artes-instagram/scripts/checar_ambiente.py`.

## Pastas

```
kifer.saude/2027-05/reels/
  video-05-05-tema.mp4
  capa-05-05-tema.jpg
  fonte/
    video-05-05-tema.py      desenho, som e capa
    legenda-05-05-tema.md    legenda, narração, fontes e o que rever
    _conferir/               folhas de revisão, não vão para o GitHub
```

O nome leva a data de publicação e o tema.

## Começar

```python
"""05/05, tema em uma frase. A metáfora em uma frase."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 24.0; T2, T3, T4 = 4.4, 14.0, 19.5

def draw(c, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(TERRA))
    ...
def trilha(S): ...
def capa(c): ...
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
```

## Comandos

| Comando | O que sai |
|---|---|
| `python video-05-05-tema.py folha` | 16 quadros espalhados, em segundos |
| `python video-05-05-tema.py folha 4 4.2 4.4` | os instantes pedidos |
| `python video-05-05-tema.py quadro 7.5` | um quadro em tamanho real |
| `python video-05-05-tema.py capa` | a capa e como ela fica nos cortes |
| `python video-05-05-tema.py tudo` | vídeo, som, capa e folha de revisão |
| `python video-05-05-tema.py som` | refaz só o som |

Trabalhe com `folha` e `quadro`. O `tudo` só no fim, porque desenha centenas de quadros (cerca de 40 segundos para 26 segundos de vídeo em uma máquina de quatro núcleos).

## Exportação

MP4, H.264, 1080 x 1920, 30 quadros por segundo, CRF 16, preset slow, yuv420p, cor bt709, faststart. Som AAC 192 kbps, 48 kHz, estéreo. Saem arquivos de 2,5 a 6,5 MB.

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_space,duration -of default=nw=1 video.mp4
```

## Capa

O feed mostra a capa em 3:4, de y 240 a y 1680, e em alguns lugares em quadrado, de y 420 a y 1500. **O essencial fica entre y 450 e y 1490.** Topo e base recebem só fundo.

- Pode ser um quadro do vídeo, se couber nesse espaço. Em quatro dos sete não coube, e a capa foi redesenhada com o mesmo cenário e o texto maior.
- Título de 100 a 190 px, legível em miniatura.
- Conte a pergunta, não a resposta.
- Ao lado das outras capas do perfil, tem que parecer da mesma família sem ser igual.
- Compare o arquivo `-capa-cortes.jpg` que o comando `capa` gera.

## Problemas conhecidos

- **`import skia` falha com `libEGL`:** instale as três bibliotecas acima.
- **Aviso de Fontconfig:** pode ignorar, as fontes vêm de `marca/fontes`.
- **Vídeo com cor lavada:** faltou marcar bt709. `gravar` já marca.
- **Windows e Mac:** o arquivo precisa da linha `if __name__ == '__main__'`, por causa dos processos em paralelo.
- **Repositório pesado:** não suba o vídeo mudo nem versões de teste. Só a final.
