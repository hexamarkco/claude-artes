# Cartinha de Natal

Uma carta escrita à mão que sai do envelope, com trilha original composta por código. Feita em 23/12/2026 para a Luiza postar nos stories. A postagem é dela e não foi conferida aqui.

| Arquivo | O que é |
|---|---|
| [stories.mp4](stories.mp4) | vídeo em pé, 1080 x 1920, 12,5 s, com som. É a versão escolhida para postar |
| [quadrada.mp4](quadrada.mp4) | a primeira versão em vídeo, 1080 x 1080, com som |
| [quadrada.png](quadrada.png) | a mesma cartinha parada |

## Legendas

1. Uma cartinha para você 💌 Feliz Natal e obrigada por confiar em mim para cuidar de quem você ama 🧡
2. Feliz Natal! 🎄 Que não falte saúde, paz e abraço apertado na sua casa. Com carinho, Luiza 🧡
3. Boas festas! 🎄 Obrigada por estar comigo esse ano. Que 2027 venha com muita saúde para você e sua família 🧡

## Código

Na pasta `fonte/`. `marca_kifer.py` busca fontes, logos e ícones em `marca/`. Precisa de weasyprint, pymupdf e Pillow, scipy, scikit-image e ffmpeg. Para gerar em outro lugar, indique a pasta em `KIFER_SAIDA`.

`cartinha.py` faz a imagem, `video.py` faz o vídeo sem som e `trilha.py` junta a música. Para a versão em pé, rode o `video.py` com `FORMATO=stories` e junte a mesma trilha com o ffmpeg.
