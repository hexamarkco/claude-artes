# Instruções para qualquer IA que abrir este repositório

Aqui ficam as artes e os vídeos de Instagram de `@kifer.saude`, `@souluizakifer` e `@sounickmartins`. O repositório é a ponte entre a Luiza, o Nick e as IAs que trabalham com eles (Claude, ChatGPT, Codex ou outra). Responda em português do Brasil.

**O pedido vem em uma frase**, como "faz uma arte de tal coisa", "faz um vídeo sobre isso" ou "continua de onde parou". Trate como pedido completo. Não peça briefing, não peça prompt e não explique este repositório. Leia, faça, mostre e salve.

## Pedido de arte no ChatGPT, Codex ou outra IA que não seja o Claude

Três passos, sem ler o repositório inteiro:

1. Abra [PRODUCAO.md](.claude/skills/artes-instagram/PRODUCAO.md) e leia até o fim. É uma página.
2. Procure a ficha do tema em [kifer.saude/fichas](kifer.saude/fichas/README.md). Com ficha, siga. Sem ficha, crie três capas de ideias diferentes.
3. **Mostre as três capas e pare.** A Luiza ou o Nick escolhem. Só depois faça o resto.

O Claude cria as ideias e as fichas, e segue o roteiro abaixo.

## Roteiro de todo pedido

1. **Atualize** sua cópia da `main` e leia [ANDAMENTO.md](ANDAMENTO.md) e o histórico de temas do perfil ([@kifer.saude](kifer.saude/TEMAS.md)).
2. **Abra a skill certa** e siga até o fim, com as referências que ela manda ler:
   - Arte, carrossel, post, story, capa: [.claude/skills/artes-instagram/SKILL.md](.claude/skills/artes-instagram/SKILL.md)
   - Vídeo, Reels, animação: [.claude/skills/videos-reels/SKILL.md](.claude/skills/videos-reels/SKILL.md)
3. **Olhe** as artes aprovadas antes de criar. Abra as imagens, não só os nomes.
4. **Faça e revise** olhando o resultado.
5. **Salve** no GitHub e atualize o histórico de temas e o andamento.
6. **Mostre** a peça e a legenda, em poucas linhas.

"Continua" ou "faz as que faltam" quer dizer pegar o próximo item da lista "Próximo passo" do `ANDAMENTO.md`.

## Salvar

Nada fica só na conversa. Tudo o que for feito vai para o GitHub, mesmo sem aprovação, com o estado escrito.

- Arte: `<perfil>/<ano-mês de publicação>/<tema>/01.jpg`, com `fonte/` ao lado.
- Vídeo: `<perfil>/<ano-mês>/reels/`, com capa, legenda e `fonte/`.
- Uma linha no índice do perfil (`kifer.saude/README.md`), que diz onde está cada arte.
- O estado, sempre no histórico de temas. Veja abaixo.
- Atualize o `ANDAMENTO.md`: o que ficou pronto, o que espera ok, o próximo passo.
- Correção que eles fizeram vai também para `references/correcoes.md` da skill.

## Histórico de temas

Pedido da Luiza, vale para toda IA. O arquivo é `<perfil>/TEMAS.md`, hoje [kifer.saude/TEMAS.md](kifer.saude/TEMAS.md). Se o perfil ainda não tem, crie no mesmo formato no primeiro tema.

- **Antes de propor ou criar qualquer tema**, leia o histórico, para não repetir.
- **Registre na mesma sessão** todo tema proposto, aprovado, trocado, descartado ou publicado, mesmo que a arte nunca seja feita.
- O estado de cada post fica só ali. Os outros arquivos apontam para ele. As regras de preenchimento estão no fim do próprio arquivo.

## Enviar

Envie direto para a `main`, em commits pequenos, com mensagem em português. Antes de cada envio traga a `main` de novo, porque outra IA pode ter gravado. Se a sua ferramenta só permite pull request, abra, junte se tiver permissão e, se não tiver, avise a Luiza com o link. Eles já perderam artes de vista em pull request parado.

**Sem acesso de escrita?** Entregue na conversa os arquivos com os nomes e pastas certos e o texto exato das linhas do histórico de temas, do índice e do `ANDAMENTO.md`. Diga que falta salvar, para ela ou outra IA subir.

## Nunca

- Apagar, mover ou reescrever arte que já existe. Versão nova ganha pasta nova, com `-v2`.
- Publicar, agendar ou aprovar post. Isso é deles.
- Escolher a capa no lugar deles, quando você produz a partir de ficha ou propõe as três capas.
- Tratar o silêncio como aprovação. Aprovado é só o que o Nick ou a Luiza disseram que está aprovado.
- Colocar aqui senha, chave, telefone, dado de cliente, valor de contrato, assunto de família ou anotação interna. **O repositório é público.**
- Subir logo de operadora, fonte paga ou foto sem licença conferida.
- Gastar crédito de imagem à toa. Primeiro a versão em baixa qualidade.
- Inventar fato sobre plano de saúde ou medicina.
