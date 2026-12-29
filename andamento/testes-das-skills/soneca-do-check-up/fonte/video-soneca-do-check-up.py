"""A soneca do check-up. Peça de teste da skill, feita do zero em 29/12/2026.
Frase: todo mundo aperta soneca no check-up e o ano passa.
Mundo: um despertador. Cada soneca vira um mês, com uma desculpa. No fim o corpo não tem soneca."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 22.4; T2, T3, T4 = 4.4, 12.6, 17.2
M = [('JAN', 'Depois do Carnaval.'), ('ABR', 'Quando esfriar.'), ('JUL', 'Nas férias.'), ('OUT', 'Depois do feriado.'), ('DEZ', 'Ano que vem.')]
PASSO = (T3 - T2 - .5) / 5
def aperta(t):
    """0 solto, 1 apertado, no instante de cada soneca"""
    return max([math.exp(-abs(t - a) * 14) for a in [3.7] + [T2 + (i + 1) * PASSO for i in range(4)]])
def toca(t):
    if t < 3.7: return 1
    if t > T3: return 0
    k = (t - T2) % PASSO if t > T2 else 0
    return pr(k, PASSO * .62, PASSO * .7) * (t > T2)
def relogio(c, x, y, s, t, visor, ligado=True):
    v = toca(t) if ligado else 0
    c.save(); c.translate(x + 9 * math.sin(t * 60) * v, y); c.rotate(2.2 * math.sin(t * 47) * v); c.scale(s, s)
    for sg in (-1, 1):   # sinos e pés
        c.save(); c.translate(sg * 215, -330); c.rotate(sg * 32); c.drawArc(skia.Rect(-120, -95, 120, 145), 180, 180, True, P(CORAL)); rr(c, -13, -128, 26, 44, 10, P(MUST)); c.restore()
        c.save(); c.translate(sg * 215, 330); c.rotate(sg * -28); rr(c, -26, -30, 52, 130, 26, P(TERRA_D)); c.restore()
    ap = aperta(t) if ligado else 0
    rr(c, -130, -500 + 44 * ap, 260, 160, 34, P(MUST)); tx(c, 'SONECA', 0, -420 + 44 * ap, 44, 800, DARK, 0, 'c')
    c.drawCircle(0, 0, 380, P(TERRA_L)); c.drawCircle(0, 0, 330, P(CREAM)); visor(c)
    c.restore()
    if v:
        for k in range(3):
            r = 470 * s + k * 62 + (t * 160) % 62; a = .5 * v * (1 - k / 3)
            for b in (205, 295): c.drawArc(skia.Rect(x - r, y - 130 * s - r, x + r, y - 130 * s + r), b, 40, False, P(MUST, a, 12))
def fundo(c, cor, tint, a=.5): c.drawRect(skia.Rect(0, 0, W, H), P(cor)); fig(c, A + 'ks-cream.png', 760, 1240, 2100, a, -12, tint)
def cena1(c, t):
    fundo(c, DARK, BROWN, .8)
    def v(c): fig_ic(c); tx(c, 'CHECK-UP', 0, 150, 98, 800, TERRA, -.03, 'c')
    relogio(c, 505, 1130 + 60 * (1 - ob(pr(t, 0, .4))), .98, t, v)
    sobe(c, 'O alarme do', 80, 380, 112, pr(t, .1, .5), color=SAND, w=400); sobe(c, 'check-up tocou.', 80, 500, 112, pr(t, .2, .6))
    k = pr(t, 2.1, 2.5)
    if k: c.save(); c.translate(80, 1590); s = ob(k); c.scale(s, s); wd = tw('E você?', 84) + 90; rr(c, 0, -84, wd, 128, 30, P(CORAL)); tx(c, 'E você?', 45, 8, 84, 800, PAPER); c.restore()
def fig_ic(c):   # coração com batimento, símbolo do exame
    q = forma([(0, -20), (-150, -110, -140, -250, -70, -250), (-20, -250, 0, -205, 0, -205), (0, -205, 20, -250, 70, -250), (140, -250, 150, -110, 0, -20)]); c.drawPath(q, P(CORAL))
    linha(c, [(-96, -150), (-40, -150), (-16, -196), (18, -104), (40, -150), (96, -150)], P(CREAM, 1, 15))
def folhinha(c, t):
    """visor de plaquinhas. O mês cai quando a soneca é apertada"""
    i = min(4, int(max(0, t - T2) / PASSO)); u = (t - T2) - i * PASSO; k = oc(pr(u, 0, .28)) if i or t > T2 else 1
    rr(c, -250, -150, 500, 300, 40, P(DARK))
    ant = M[i - 1][0] if i else M[0][0]; at = M[i][0]
    def meia(s, cima, esc=1.0):
        c.save(); c.clipRect(skia.Rect(-250, -150, 250, -3) if cima else skia.Rect(-250, 3, 250, 150)); c.scale(1, esc); tx(c, s, 0, 74, 206, 800, MUST, -.02, 'c'); c.restore()
    meia(at, True); meia(ant if k < 1 else at, False)
    if k < 1: meia(ant if k < .5 else at, k < .5, max(.02, abs(1 - 2 * k)))
    c.drawRect(skia.Rect(-250, -3, 250, 3), P(EB_))
EB_ = '#170C05'
def cena2(c, t):
    i = min(4, int((t - T2) / PASSO)); u = t - T2 - i * PASSO
    fundo(c, [TERRA, TERRA_L, TERRA, TERRA_L, TERRA_D][i], [TERRA_L, TERRA, TERRA_L, TERRA, TERRA][i])
    relogio(c, 505, 1130, .98, t, lambda c: folhinha(c, t))
    s = M[i][1]; z = min(124, 124 * 850 / tw(s, 124)); tx(c, 'Agora não.', 80, 370, 76, 400, SAND, a=pr(u, .1, .3)); sobe(c, s, 80, 505, z, pr(u, .15, .5), color=MUST if i == 4 else CREAM)
    for n in range(i + 1):   # um z para cada soneca
        k = ob(pr(t, T2 + n * PASSO, T2 + n * PASSO + .35), 1.5); c.save(); c.translate(742 + n * 38, 730 - n * 34); c.rotate(-12 + 5 * math.sin(t * 2 + n)); c.scale(k, k); tx(c, 'z', 0, 0, 84 + n * 14, 800, CREAM, 0, 'c'); c.restore()
def cena3(c, t):
    u = t - T3; fundo(c, DARK, BROWN, .8); b = 1 + .05 * max(0, math.sin(u * 7)) ** 6
    c.save(); c.translate(505, 1010); c.scale(2.5 * b, 2.5 * b); c.translate(0, 135); fig_ic(c); c.restore()
    sobe(c, 'O corpo não', 80, 420, 136, pr(u, .1, .5)); sobe(c, 'tem soneca.', 80, 562, 136, pr(u, .22, .62), color=MUST)
    a = pr(u, 1.4, 1.7); d = 30 * (1 - oc(a))
    if a: rr(c, 80, 1360 + d, 850, 190, 34, P(CREAM, a)); tx(c, 'Escolhe um dia e', 124, 1442 + d, 62, 700, BROWN, a=a); tx(c, 'marca antes de sair daqui.', 124, 1514 + d, min(62, 62 * 760 / tw('marca antes de sair daqui.', 62)), 800, TERRA, a=a)
def cena4(c, t):
    u = t - T4; fundo(c, MUST, TERRA, .1)
    sobe(c, 'Há quantos', 80, 430, 142, pr(u, .15, .55), color=DARK); sobe(c, 'meses você', 80, 578, 142, pr(u, .25, .65), color=DARK); sobe(c, 'adia o seu?', 80, 726, 142, pr(u, .35, .75), color=TERRA)
    relogio(c, 800, 1010, .40, t, lambda c: tx(c, '?', 0, 150, 430, 800, TERRA, 0, 'c'), ligado=False)
    a = pr(u, .9, 1.2); tx(c, 'Comenta só', 80, 1010, 80, 700, DARK, a=a); tx(c, 'o número.', 80, 1100, 80, 800, DARK, a=a)
    campo(c, t, T4 + 1.4, 1340, '8, que vergonha', 11); assina(c, 1500, DARK, pr(u, 1.5, 1.8))
def draw(c, t):
    if t < T2: cena1(c, t)
    elif t < T3: cena2(c, t)
    else: cena3(c, t)
    if T3 - .3 < t < T3 + .3:   # o visor apaga e o escuro toma a tela
        if t < T3: c.drawCircle(505, 1130, 1500 * io(pr(t, T3 - .22, T3)), P(DARK))
    if t > T4 - .3:             # o coração cresce até virar a cena final
        k = io(pr(t, T4 - .3, T4 + .15)); q = skia.Path(); q.addCircle(505, 1150, 1650 * k); c.save(); c.clipPath(q, True); cena4(c, t); c.restore()
def trilha(S):
    H_ = [([57, 60, 64, 67], 41), ([55, 59, 62, 67], 43)]
    def alarme(a, b):
        while a < b: [S.add(S.bip(1760 if j % 2 else 1480, .07), a + j * .1, .13) for j in range(4)]; a += .62
    alarme(.05, 3.6); S.batida(.4, T3 - .4, H_, 108, 'rhodes', .7, (0, 3, 5), True)
    ap = [3.7] + [T2 + (i + 1) * PASSO for i in range(4)]
    for a in ap: S.add(S.bumbo(80, .25), a, .6); S.add(S.pop(700, 160), a, .4)
    for i in range(5): S.add(S.tecla(), T2 + i * PASSO + .05, .5); S.add(S.marimba(76 - i * 2), T2 + i * PASSO + .2, .2); alarme(T2 + i * PASSO + PASSO * .64, T2 + (i + 1) * PASSO - .15)
    S.add(S.whoosh(.6, 200, 2500), T3 - .35, .2)
    for i in range(5): S.add(S.bumbo(48, .3), T3 + .2 + i * .9, .6); S.add(S.bumbo(44, .3), T3 + .42 + i * .9, .4)
    S.add(S.sino(79, 1.6), T3 + 1.4, .14); S.add(S.whoosh(.5, 300, 4000), T4 - .3, .15); S.batida(T4, DUR - 1, H_, 108, 'rhodes', .9, (0, 3, 5), True)
    [S.add(S.tecla(), T4 + 1.75 + i * .09, .25, .2) for i in range(15)]; [S.add(S.rhodes(n, .95), DUR - 1 + j * .05, .12) for j, n in enumerate([57, 64, 67, 72])]
def capa(c):
    t = 2.0; fundo(c, TERRA, TERRA_L); relogio(c, 540, 1160, .80, .0131, lambda c: (fig_ic(c), tx(c, 'CHECK-UP', 0, 150, 98, 800, TERRA, -.03, 'c')))
    tx(c, 'Soneca no', 540, 585, 150, 400, SAND, al='c'); tx(c, 'check-up?', 540, 735, 178, 800, CREAM, -.045, 'c')
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
