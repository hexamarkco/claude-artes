"""Desenha os rótulos das latas, em 2D, que o lata.py aplica no cilindro. Textura de 4096 x 2412, frente no meio."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
AQ = pathlib.Path(__file__).resolve().parent / 'imagens'
TW, TH = 4096, 2412; M = TW // 2
def t(x, y, s, c, txt, w=800, ls=-.05): return tx(x, y, txt, s, c, w, 'middle', f'{ls}em')
def rotulo(linhas, fundo, letra, faixa, letra_faixa, detalhe, base, fx=1560):
    o = rt(0, 0, TW, TH, 0, fundo)
    # raio tom sobre tom, grande e cortado, repetido na volta da lata
    for k in (-1, 0, 1):
        cx = M + k * 1500 + 380
        o += poli([(cx - 250, -50), (cx + 330, -50), (cx + 40, 900), (cx + 420, 900), (cx - 520, 2500), (cx - 180, 1320), (cx - 560, 1320)], detalhe)
    o += rt(0, 0, TW, 150, 0, letra)
    for y, s, txt in linhas: o += t(M, y, s, letra, txt, 800, -.03)
    o += rt(0, fx, TW, 330, 0, faixa)
    o += t(M, fx + 108, 104, letra_faixa, 'SABOR', 700, .16) + t(M, fx + 286, 168, letra_faixa, 'ENERGÉTICO', 800, -.035)
    o += t(M, fx + 505, 88, letra, base[0], 700, -.02) + t(M, fx + 616, 88, letra, base[1], 700, -.02)
    return g_(o)
R = {
 'plano': rotulo([(620, 362, 'PLANO'), (905, 230, 'DE'), (1350, 370, 'SAÚDE')], CR, TE, DD, GO, SD, ('contém desconto', 'não garante cobertura')),
 'ferias': rotulo([(580, 292, 'FÉRIAS')], GO, DD, TE, OF, '#dfb468', ('', ''), 760),
 'dieta': rotulo([(590, 340, 'DIETA')], TE, OF, GO, DD, '#7a2711', ('', ''), 760),
 'liso': g_(rt(0, 0, TW, TH, 0, CR)),
}
for n, h_ in R.items(): fotografar(h_, TW, TH).save(AQ / f'rotulo-{n}.png'); print(n)
