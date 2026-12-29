# Animação, ritmo e transições

## Um quadro é uma função do tempo

`draw(c, t)` desenha o instante `t`. Nada fica guardado de um quadro para o outro. Isso permite ver qualquer segundo na hora, corrigir um pedaço e gerar em paralelo. Sorteio usa semente fixa, senão treme.

```python
k = pr(t, 1.2, 1.6)              # progresso de 0 a 1 entre 1,2 e 1,6 s
y = lerp(1100, 700, oq(k))       # sobe e freia
tx(c, 'Internou.', 80, y, 160, 800, TERRA, a=k)
```

Mantenha os tempos das cenas em variáveis no topo e escreva o resto em relação a elas (`T2+.45`). Mudar o ritmo vira mexer em um número.

## Curvas

| Função | Sensação | Uso |
|---|---|---|
| `oc`, `oq` | chega rápido e freia | texto e objeto entrando |
| `io` | acelera e freia | câmera, portas, deslocamento |
| `ob` | passa do ponto e volta | carimbo, etiqueta, número que aparece |
| linear | mecânico | estrada, ponteiro, contagem |

Entrada de 0,25 a 0,5 s. Movimento de câmera de 0,6 a 0,9 s. Sequência de itens com 0,08 a 0,16 s entre um e outro.

## O que dá vida

- **Antecipação e consequência.** O boleto bate três vezes antes de quebrar o teto. A trinca aparece antes da quebra.
- **Reação.** O personagem se assusta, o placar muda, a placa balança.
- **Detalhe contínuo e pequeno:** balanço do varal, luz da ambulância, cursor piscando. Um por cena.
- **Pausa.** Depois de uma batida forte, meio segundo quase parado para a pessoa ler.
- **Partes ligadas:** pano, corda e cabo respondem com atraso ao movimento.

Tudo pulando ao mesmo tempo cansa e parece modelo pronto. Um movimento principal por vez.

## Transições

A passagem nasce do mundo do vídeo. As que já foram usadas:

- a porta do elevador abre e mostra a próxima cena
- o mercúrio cresce e vira a linha do mapa
- a câmera anda pelo varal até a próxima roupa
- a placa passa por cima da câmera
- a lupa cresce até o fundo virar a cena nova
- a câmera entra pela porta do quarto

Dissolver tudo em branco, girar ou dar zoom sem motivo é o recurso de quem não teve ideia. Um corte seco no tempo da música é melhor. Durante a troca, os textos das duas cenas não podem ficar legíveis um sobre o outro.

## Quadro a quadro, para achar defeito

Gere folhas em volta das passagens: `python video.py folha 4.0 4.2 4.4 4.6 4.8 5.0`. Quase todo defeito mora ali: texto cortado, camada aparecendo antes, objeto que pula.

## Peças do `cena.py`

| Função | O que faz |
|---|---|
| `pr`, `lerp`, `chave` | progresso, mistura, quadros-chave |
| `tx`, `tw`, `sobe` | texto com espaçamento certo, largura, linha que sobe de trás de uma máscara |
| `rr`, `linha`, `forma`, `cruz` | cartão, traço, polígono com curvas, cruz de saúde |
| `parte`, `ponta` | traço que se desenha, posição da ponta |
| `fig` | imagem, com giro, cor e transparência |
| `campo` | campo de comentário que digita |
| `assina` | símbolo e @kifer.saude |
| `sombra` | sombra suave. Evite, veja "Estilo de hoje" no `SKILL.md` |
| `folha`, `quadro`, `gravar`, `rodar` | revisão e exportação |

O resto é skia: `c.save()`, `c.translate`, `c.rotate`, `c.clipPath`, `c.restore()`. Os exemplos mostram personagem, perspectiva de estrada, física de pano e lupa com ampliação.
