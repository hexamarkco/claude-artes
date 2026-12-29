"""26/01, três perguntas antes de assinar. A caneta para no ar e uma lupa acha as três perguntas no contrato.
python3 video-26-01-tres-perguntas.py folha 0 1 2   prévia | python3 video-26-01-tres-perguntas.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar Q (as três perguntas) e T4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 26.0; Q = [4.6, 9.8, 15.0]; T4 = 20.2; R = 418; CXL, CYL = 510, 850
PERG = [(['Quais', 'hospitais eu', 'posso usar?'], 'Olha a rede pelo', 'nome exato do plano.', 640), (['Quanto', 'tempo eu', 'espero?'], 'Cirurgia pode ter carência', 'de até 180 dias.', 1000), (['Como o', 'preço', 'sobe?'], 'Tem o reajuste do ano', 'e a faixa de idade.', 1330)]

def papel(c, t, feito=0):
    q = forma([(110, 250), (980, 250), (980, 1800), (110, 1800)]); sombra(c, q, 14, 22, .42, 26); c.drawPath(q, P(PAPER))
    c.drawRect(skia.Rect(110, 250, 980, 274), P(TERRA)); tx(c, 'Contrato', 176, 400, 96, 800, TERRA, -.04); tx(c, 'do seu plano de saúde', 176, 462, 48, 700, BROWN)
    rng = np.random.default_rng(3)
    for k, y0 in enumerate((560, 910, 1250)):
        tx(c, f'Cláusula {k+1}', 176, y0, 34, 'p6', TERRA, 0); rr(c, 176, y0+34, 8, 206, 4, P(SAND))
        for i in range(6): w = rng.uniform(560, 720) if i < 5 else 330; rr(c, 212, y0+38+i*37, w, 13, 6, P('#CDBEAC'))
        if feito > k:
            z = ob(min(1, feito-k), 1.8); c.save(); c.translate(880, y0+110); c.rotate(6-5*k); c.scale(z, z); m = skia.Path(); m.addRect(skia.Rect(-82, -82, 82, 82)); sombra(c, m, 5, 9, .25, 8); c.drawPath(m, P([MUST, CORAL, SAGE][k])); tx(c, str(k+1), 0, 44, 124, 800, DARK, al='c'); c.restore()
    c.drawLine(176, 1690, 700, 1690, P(BROWN, 1, 5)); tx(c, 'Assinatura', 176, 1740, 34, 'p5', BROWN, 0)
def mesa(c): c.drawRect(skia.Rect(0, 0, W, H), P(TERRA)); fig(c, A+'ks-rust-tone.png', 220, 900, 2100, .9, -14)
def caneta(c, x, y, r=0, s=1):
    """ponta da caneta em x, y"""
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.rotate(38); b = forma([(0, 0), (-34, -96), (-46, -130), (-46, -640), (46, -640), (46, -130), (34, -96)]); sombra(c, b, 26, 20, .35, 18)
    c.drawPath(forma([(0, 0), (-34, -96), (34, -96)]), P(MUST)); c.drawPath(forma([(0, 0), (-9, -26), (9, -26)]), P(DARK)); rr(c, -46, -640, 92, 545, 26, P(DARK)); c.drawRect(skia.Rect(-46, -330, 46, -300), P(MUST)); rr(c, -26, -610, 14, 260, 7, P('#5A4130')); rr(c, 28, -626, 22, 230, 10, P(MUST)); c.restore()
def lupa(c, x, y, t, fala, k):
    """lente com o contrato ampliado; quando a pergunta chega, o papel clareia e o texto entra"""
    cir = skia.Path(); cir.addCircle(x, y, R); cabo = forma([(R*.70, R*.76), (R*.80, R*.66), (R*1.55, R*1.41), (R*1.36, R*1.60)])
    c.save(); c.translate(x, y); sombra(c, cabo, 14, 22, .4, 18); c.drawPath(cabo, P(DARK)); linha(c, [(R*.73, R*.73), (R*.92, R*.92)], P(MUST, 1, 62)); c.restore(); sombra(c, cir, 18, 28, .45, 26)
    c.save(); c.clipPath(cir, True); mesa(c); z = 1.9; c.save(); c.translate(x, y); c.scale(z, z); c.translate(-x, -y); papel(c, t); c.restore()
    if fala is not None:
        a = pr(k, 0, .18); c.drawCircle(x, y, R, P(CREAM, .965*a)); l, _, _, _ = PERG[fala]; cor = [TERRA, TERRA, TERRA][fala]
        n = ob(pr(k, .1, .45), 1.6)
        if n > 0: c.save(); c.translate(x, y-268); c.scale(n, n); c.drawCircle(0, 0, 74, P([MUST, CORAL, SAGE][fala])); tx(c, str(fala+1), 0, 36, 100, 800, DARK, al='c'); c.restore()
        sz = min(132, 132*668/max(tw(s, 132) for s in l))
        for j, s in enumerate(l):
            kk = pr(k, .3+j*.14, .62+j*.14); wd = tw(s, sz); sobe(c, s, x-wd/2, y-60+(sz*.98)*j+34, sz, kk, color=cor if j else DARK)
    c.restore(); c.drawCircle(x, y, R, P(MUST, 1, 34)); c.drawCircle(x, y, R-19, P('#B9893E', 1, 5))
    g = skia.Path(); g.addArc(skia.Rect(x-R+48, y-R+48, x+R-48, y+R-48), 200, 46); c.drawPath(g, P('#FFFFFF', .55, 13))
def cartao(c, t, a0, l1, l2, a1):
    a = pr(t, a0, a0+.25)*(1-pr(t, a1, a1+.2))
    if a: d = 40*(1-oc(a)); rr(c, 80, 1330+d, 860, 200, 38, P(DARK, a)); tx(c, l1, 124, 1414+d, min(62, 62*770/tw(l1, 62, 700)), 700, SAND, a=a); tx(c, l2, 124, 1492+d, min(68, 68*770/tw(l2, 68)), 800, MUST, a=a)

def abertura(c, t):
    mesa(c); zoom = 1+.12*io(pr(t, 0, 3.0))*(1-io(pr(t, 3.3, 4.05))); c.save(); c.translate(540, 1500); c.scale(zoom, zoom); c.rotate(-2); c.translate(-540, -1500)
    papel(c, t); risco = io(pr(t, .1, .95))   # começa a assinar e para
    q = skia.Path(); q.moveTo(210, 1676); q.cubicTo(240, 1560, 290, 1560, 270, 1660); q.cubicTo(262, 1710, 320, 1640, 350, 1632)
    if risco: c.drawPath(parte(q, risco), P(DARK, 1, 9))
    pm = skia.PathMeasure(q, False); p = pm.getPosTan(pm.getLength()*max(.001, risco)); px, py = (p[0].x(), p[0].y()) if hasattr(p[0], 'x') else (p[0], p[1])
    foge = oc(pr(t, 1.05, 1.35)); caneta(c, px+foge*70+(5*math.sin(t*46) if 1.05 < t < 1.6 else 0), py-foge*110+8*math.sin(t*2.4)*foge, 6*foge); c.restore()
    k = pr(t, 1.0, 1.3)
    if k:
        c.drawRect(skia.Rect(0, 0, W, H), P('#1D0E06', .38*k)); s = ob(k, 1.3); c.save(); c.translate(505, 560); c.rotate(-3); c.scale(s, s); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-435, -220, 435, 226), 44, 44)); sombra(c, q, 10, 18, .4, 18); c.drawPath(q, P(CORAL)); tx(c, 'Não assina', 0, -30, 154, 800, PAPER, -.045, 'c'); tx(c, 'ainda.', 0, 142, 190, 800, DARK, -.05, 'c'); c.restore()
    cartao(c, t, 2.4, 'Antes, faz estas', 'três perguntas.', 9)
def busca(c, t):
    mesa(c); i = max(j for j in range(3) if t >= Q[j]-.45 or j == 0); feito = sum(oc(pr(t, Q[j]+4.55, Q[j]+4.9)) if j < 2 else 0 for j in range(3))
    c.save(); c.translate(540, 1500); c.rotate(-2); c.translate(-540, -1500); papel(c, t, feito); c.restore(); c.drawRect(skia.Rect(0, 0, W, H), P('#1D0E06', .30))
    # caminho da lente: entra pela direita, para na leitura, desce e volta entre uma pergunta e outra
    pts = [(Q[0]-.5, Q[0]+.35, (1650, 1500), (CXL, CYL))]
    x, y = 1650, 1500
    if t >= Q[0]-.5: k = oc(pr(t, Q[0]-.5, Q[0]+.35)); x, y = lerp(1650, CXL, k), lerp(1500, CYL, k)
    for a, dx in ((Q[1], 1), (Q[2], -1)):
        k = pr(t, a-.7, a+.3)
        if 0 < k < 1: e = io(k); x, y = CXL+dx*150*math.sin(2*math.pi*e), CYL+300*math.sin(math.pi*e)
    x += 5*math.sin(t*1.3); y += 6*math.sin(t*1.7)
    fala, k = None, 0
    for j in range(3):
        fim_ = Q[j+1]-.7 if j < 2 else 99
        if Q[j]+.15 <= t < fim_: fala, k = j, t-Q[j]-.15
        elif fim_ <= t < fim_+.18: fala, k = j, .18*(1-(t-fim_)/.18)
    lupa(c, x, y, t, fala, k)
    for j in range(3): cartao(c, t, Q[j]+1.7, PERG[j][1], PERG[j][2], Q[j+1]-.8 if j < 2 else T4-.2)
def fim(c, t):
    u = t-T4; c.drawRect(skia.Rect(0, 0, W, H), P(CREAM)); fig(c, A+'ks-rust-tone.png', 860, 1250, 2000, .13, -10)
    sobe(c, 'Qual dessas', 80, 420, 144, pr(u, .15, .55), color=TERRA, tr=-.045); sobe(c, 'ninguém', 80, 566, 144, pr(u, .25, .65), color=TERRA, tr=-.045); sobe(c, 'te contou?', 80, 712, 144, pr(u, .35, .75), color=DARK, tr=-.045)
    for j, (cor, s) in enumerate(((MUST, 'Hospitais'), (CORAL, 'Carência'), (SAGE, 'Reajuste'))):
        k = pr(u, .9+j*.16, 1.25+j*.16)
        if k: z = ob(k, 1.6)*(1+.05*math.sin(max(0, u-2)*5-j*1.1)*pr(u, 2, 2.3)); c.save(); c.translate(216+j*294, 950); c.rotate((-4, 2, -2)[j]); c.scale(z, z); m = skia.Path(); m.addRect(skia.Rect(-134, -134, 134, 134)); sombra(c, m, 7, 12, .22, 10); c.drawPath(m, P(cor)); tx(c, str(j+1), 0, 36, 170, 800, DARK, al='c'); tx(c, s, 0, 100, 42, 700, DARK, al='c'); c.restore()
    a = pr(u, 1.5, 1.8); tx(c, 'Comenta 1, 2 ou 3.', 80, 1230, 88, 800, DARK, a=a)
    b = pr(t, T4+1.8, T4+2.1); rr(c, 172, 1290, 770, 124, 62, P(SAND, b)) if b else None; campo(c, t, T4+1.85, 1352, '2, ninguém me falou', 13); assina(c, 1510, DARK, pr(u, 1.9, 2.2))
def draw(c, t):
    if t < Q[0]-.5: abertura(c, t)
    elif t < T4+.3:
        busca(c, t); a = 1-pr(t, Q[0]-.5, Q[0]-.2)
        if a > 0: c.saveLayerAlpha(None, int(255*a)); abertura(c, t); c.restore()
    if t >= T4-.25: k = io(pr(t, T4-.25, T4+.25)); c.save(); q = skia.Path(); q.addCircle(CXL, CYL, R+(1750-R)*k); c.clipPath(q, True); fim(c, t); c.restore()
def trilha(S):
    H_ = [([64, 67, 71, 74], 40), ([60, 64, 67, 71], 48), ([57, 60, 64, 67], 45), ([59, 63, 66, 69], 47)]
    r_ = S.filt(S.noise(int(.85*S.SR)), [1800, 5200], 'band')*np.abs(np.sin(np.arange(int(.85*S.SR))/S.SR*16))**.6; S.add(r_, .1, .10, .2)
    S.add(S.pop(900, 120), 1.0, .5); S.add(S.bumbo(), 1.0, .9); S.add(S.aro(), 1.0, .5)
    S.batida(1.55, DUR-1.1, H_, 108, 'marimba', .85, (0, 3, 6), True)
    for j, a in enumerate(Q): S.add(S.whoosh(.75, 300, 4200, .7), a-.45, .16); S.add(S.sino(76+j*3, 1.4), a+.3, .2); [S.add(S.marimba(76+j*3+n, .6), a+.45+m*.14, .18) for m, n in enumerate((0, 4, 7))]; S.add(S.pop(260, 700), a+1.75, .16); S.add(S.palma(), a+4.6, .12) if j < 2 else None
    S.add(S.whoosh(.55, 400, 6000), T4-.3, .16); [S.add(S.pop(320+110*j, 900), T4+.95+j*.16, .26) for j in range(3)]; [S.add(S.tecla(), T4+2.2+i*.077, .2, .2) for i in range(19)]
    [S.add(S.marimba(n, 1.5), DUR-1.1+j*.07, .28) for j, n in enumerate((64, 71, 76, 83))]; S.add(S.baixo(40, 1), DUR-1.1, .4)
# capa própria, com o essencial dentro do corte do feed
def capa(c):
    mesa(c); c.save(); c.translate(540, 960); c.rotate(-2); c.translate(-545, -960+235); papel(c, 0); c.restore(); c.drawRect(skia.Rect(0, 0, 1080, 1920), P('#1D0E06', .05)); caneta(c, 590, 1480, 4, .86)
    c.save(); c.translate(540, 950); c.rotate(-3); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-440, -215, 440, 225), 44, 44)); sombra(c, q, 10, 18, .4, 18); c.drawPath(q, P(CORAL)); tx(c, 'Não assina', 0, -26, 156, 800, PAPER, -.045, 'c'); tx(c, 'ainda.', 0, 146, 192, 800, DARK, -.05, 'c'); c.restore()
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
