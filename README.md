# claude-artes

Artes e vídeos de Instagram de `@kifer.saude`, `@souluizakifer` e `@sounickmartins`, e as skills que ensinam qualquer IA a fazer as próximas.

| Procurando | Onde |
|---|---|
| O que está pronto, o que espera ok e o que vem depois | [ANDAMENTO.md](ANDAMENTO.md) |
| Todos os temas do @kifer.saude, de dezembro a junho, e o estado de cada um | [kifer.saude/TEMAS.md](kifer.saude/TEMAS.md) |
| Instruções para a IA (Claude, ChatGPT, Codex) | [AGENTS.md](AGENTS.md) |
| Ideias prontas, à espera de produção | [kifer.saude/fichas](kifer.saude/fichas/README.md) |
| Como fazemos as artes | [skill artes-instagram](.claude/skills/artes-instagram/SKILL.md) |
| Como fazemos os vídeos | [skill videos-reels](.claude/skills/videos-reels/SKILL.md) |
| Fontes, logos, ícones e cores | [marca/](marca/README.md) |

**Para pedir uma arte**, basta escrever à IA que já enxerga este repositório, por exemplo, "faz uma arte sobre carência" ou "continua as artes de abril". O ChatGPT mostra três capas e espera a escolha de vocês antes de fazer o resto.

## Onde fica cada arte

Artes separadas por perfil do Instagram e, dentro de cada perfil, por ano e mês de publicação.

```
<perfil>/<ano-mês>/<tema>/01.jpg, 02.jpg...
```

Exemplo: `kifer.saude/2027-01/dengue/01.jpg`

- `kifer.saude/`, com o índice por data em [kifer.saude/README.md](kifer.saude/README.md)
- `souluizakifer/`
- `sounickmartins/`

## Regras

- A pasta fica no perfil que publica o post. Colaboração não gera cópia nos outros perfis.
- O mês é o da publicação, não o da criação da arte.
- O nome do tema não repete o mês (`dengue`, não `jan-dengue`).
- Vídeos ficam em `<perfil>/<ano-mês>/reels/`, com a capa e a legenda.
- Capas e stories fixos dos destaques ficam em `<perfil>/destaques/`, sem mês.
- Artes de status do WhatsApp que divulgam o Instagram ficam em [kifer.saude/divulgacao-instagram/](kifer.saude/divulgacao-instagram/README.md), sem mês, com a lista do que está aprovado.
- Artes para os amigos postarem no status deles ficam em [kifer.saude/status-amigos/](kifer.saude/status-amigos/README.md), sem mês.
- Estudos de identidade ficam em `<perfil>/design-system/`, sem mês.
- Nos três perfis, os slides de um carrossel são integrados: a arte é uma faixa contínua cortada em lâminas, e algo sempre passa de uma para a outra.
- O código que gera a arte fica na pasta `fonte/` do tema, a partir de 29/12/2026.
- As preferências de criação ficam na skill `.claude/skills/artes-instagram/`, e as de vídeo em `.claude/skills/videos-reels/`.
- Tudo é salvo aqui, aprovado ou não. O estado de cada post fica no histórico de temas do perfil.
