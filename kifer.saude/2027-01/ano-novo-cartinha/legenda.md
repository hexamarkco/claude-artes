# Cartinha de Ano Novo

O lacre do envelope é um relógio. À meia-noite os fogos abrem e sai a carta, com os desejos para 2027 ticados um a um. Vídeo em pé, 1080 x 1920, 17 s, trilha original composta por código. Feita em 24/12/2026 para a Luiza postar nos stories. A postagem é dela e não foi conferida aqui.

[stories.mp4](stories.mp4) é a versão final, com o som regravado em outro formato porque o primeiro arquivo ficou mudo no celular.

## Legendas

1. Uma cartinha para o seu 2027 💌 Que ele venha com muita saúde e tempo com quem você ama 🧡
2. Feliz Ano Novo! ✨ Obrigada por caminhar comigo em 2026. Com carinho, Luiza 🧡
3. Deu meia-noite e chegou carta para você 💌 Feliz 2027!

## Código

Na pasta `fonte/`. `marca_kifer.py` busca fontes, logos e ícones em `marca/`. Precisa de weasyprint, pymupdf e Pillow, scipy, scikit-image e ffmpeg. Para gerar em outro lugar, indique a pasta em `KIFER_SAIDA`.

`video.py` faz o vídeo sem som e `trilha.py` junta a música.
