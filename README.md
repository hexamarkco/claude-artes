# kifer-artes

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
- Estudos de identidade ficam em `<perfil>/design-system/`, sem mês.
- Nos três perfis, os slides de um carrossel são integrados: a arte é uma faixa contínua cortada em lâminas, e algo sempre passa de uma para a outra.
- As preferências de criação ficam na skill `.claude/skills/artes-instagram/`.
