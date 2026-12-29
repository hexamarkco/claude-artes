"""28/01, enfermaria ou apartamento. Duas portas no corredor do hospital, e a câmera entra em cada quarto.
python3 video-28-01-enfermaria-ou-apartamento.py folha 0 1 2   prévia | python3 video-28-01-enfermaria-ou-apartamento.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar E1, E2, LEI e T4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 26.0; E1, E2, LEI, T4 = 4.6, 9.8, 14.6, 20.6
CHAO = 1240; PAR, PISO = '#EADBC4', '#C9AE8B'

def cama(c, x, y, s=1, gente=True, cor=SAGE, t=0, cama_='#FCF9F3'):
    """cama de hospital de lado; x, y = centro no chão"""
    c.save(); c.translate(x, y); c.scale(s, s); c.drawOval(skia.Rect(-250, -14, 250, 18), P('#170C05', .16))
    for wx in (-190, 190): linha(c, [(wx, -30), (wx, -96)], P('#8C7763', 1, 12)); c.drawCircle(wx, -18, 18, P(DARK)); c.drawCircle(wx, -18, 7, P(SAND))
    rr(c, -240, -120, 480, 26, 10, P('#8C7763')); rr(c, -232, -178, 464, 64, 22, P(cama_)); rr(c, -258, -300, 24, 206, 12, P(BROWN)); rr(c, 236, -236, 20, 142, 10, P(BROWN))
    c.save(); c.translate(-160, -196); c.rotate(-16); rr(c, -62, -30, 124, 54, 24, P('#FFFFFF')); c.restore()
    if gente:
        res = 3*math.sin(t*2.2+x); c.drawCircle(-150, -232, 38, P('#B9764F')); q = skia.Path(); q.addArc(skia.Rect(-190, -274, -112, -196), 170, 175); q.close(); c.drawPath(q, P(DARK)); linha(c, [(-138, -226), (-128, -226)], P(DARK, 1, 5))
        c.drawPath(forma([(-116, -150), (-112, -214-res, -40, -216-res), (60, -206-res, 130, -200), (206, -196, 226, -150), (226, -122), (-116, -122)]), P(cor)); linha(c, [(-96, -190-res), (-40, -196-res)], P(mix(cor, '#FFFFFF', .35), 1, 14))
    else: c.drawPath(forma([(-90, -150), (-86, -192, 0, -190), (226, -186), (232, -122), (-90, -122)]), P(cor))
    c.restore()
def soro(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); linha(c, [(0, 0), (0, -400)], P('#8C7763', 1, 9)); linha(c, [(-34, 0), (34, 0)], P('#8C7763', 1, 9)); linha(c, [(-30, -394), (30, -394)], P('#8C7763', 1, 8)); rr(c, 8, -390, 44, 76, 12, P('#FFFFFF', .9)); rr(c, 8, -352, 44, 38, 10, P(CORAL, .7)); c.restore()
def cortina(c, x, y0, y1, w, cor, t):
    q = skia.Path(); q.moveTo(x-w/2, y0); q.lineTo(x+w/2, y0); q.lineTo(x+w/2+8*math.sin(t*1.6), y1); n = 5
    for i in range(n): a = x+w/2-w*i/n; b = a-w/n; q.quadTo((a+b)/2, y1+20, b, y1)
    q.close(); c.drawPath(q, P(cor)); [c.drawLine(x-w/2+w*i/n, y0, x-w/2+w*i/n, y1, P(mix(cor, '#170C05', .14), 1, 6)) for i in range(1, n)]
def mesmo_quarto(c, t):   # enfermaria
    c.drawRect(skia.Rect(0, 0, W, H), P(PAR)); fig(c, A+'ks-rust-tone.png', 700, 760, 1500, .07, 10); c.drawRect(skia.Rect(0, CHAO-60, W, H), P(PISO)); c.drawRect(skia.Rect(0, CHAO-72, W, CHAO-56), P(CREAM)); c.drawRect(skia.Rect(-20, 640, W+20, 652), P('#8C7763'))
    for x, cor in ((372, CORAL), (725, MUST)): cortina(c, x, 650, CHAO-40, 74, cor, t+x)
    for i, (x, cor) in enumerate(((180, TERRA_L), (548, SAGE), (905, '#C98A4B'))): soro(c, x+128, CHAO-20, .85); cama(c, x, CHAO, .60, True, cor, t+i*2)
    for i, x in enumerate((180, 548, 905)):   # cada um com a sua tosse, o seu ronco, a sua TV
        k = (t*.8+i*.33) % 1; tx(c, ('z', 'cof', 'z')[i], x-60+30*k, 1020-110*k, 92 if i != 1 else 70, 800, TERRA, a=math.sin(math.pi*k))
def so_seu(c, t):   # apartamento
    c.drawRect(skia.Rect(0, 0, W, H), P('#B8C4AC')); fig(c, A+'ks-rust-tone.png', 320, 760, 1500, .07, -10); c.drawRect(skia.Rect(0, CHAO-60, W, H), P(PISO)); c.drawRect(skia.Rect(0, CHAO-72, W, CHAO-56), P(CREAM))
    rr(c, 110, 690, 330, 270, 16, P(CREAM)); c.drawRect(skia.Rect(128, 708, 422, 942), P('#7FA0A0')); c.drawCircle(350, 780, 36, P(MUST)); c.drawPath(forma([(128, 942), (128, 880), (210, 820, 280, 890), (340, 850, 422, 900), (422, 942)]), P('#5E7258')); c.drawRect(skia.Rect(268, 708, 282, 942), P(CREAM)); cortina(c, 104, 670, 1010, 70, CORAL, t); cortina(c, 446, 670, 1010, 70, CORAL, t+1)
    rr(c, 610, 700, 260, 160, 14, P(DARK)); c.drawRect(skia.Rect(624, 714, 856, 846), P('#5B7C7C' if int(t*2) % 3 else '#6E8E86')); q = skia.Path(); q.moveTo(724, 752); q.lineTo(770, 780); q.lineTo(724, 808); q.close(); c.drawPath(q, P(CREAM, .9))
    soro(c, 520, CHAO-20, 1.02); cama(c, 292, CHAO, .92, True, SAGE, t)
    # poltrona com o acompanhante
    rr(c, 650, CHAO-250, 280, 180, 44, P(TERRA)); c.drawPath(forma([(730, CHAO-92), (722, CHAO-240, 792, CHAO-244), (862, CHAO-240, 856, CHAO-92)]), P(MUST)); c.drawCircle(792, CHAO-286, 46, P('#8E5534')); q = skia.Path(); q.addArc(skia.Rect(742, CHAO-338, 842, CHAO-236), 180, 180); q.close(); c.drawPath(q, P(DARK)); c.drawCircle(842, CHAO-302, 22, P(DARK)); linha(c, [(772, CHAO-284), (780, CHAO-284)], P(DARK, 1, 6)); q = skia.Path(); q.moveTo(764, CHAO-262); q.quadTo(774, CHAO-254, 784, CHAO-262); c.drawPath(q, P(DARK, 1, 5))
    rr(c, 616, CHAO-150, 70, 130, 26, P(TERRA_L)); rr(c, 896, CHAO-150, 70, 130, 26, P(TERRA_L)); rr(c, 676, CHAO-104, 230, 76, 20, P(TERRA_L)); [linha(c, [(x, CHAO-34), (x, CHAO+10)], P(DARK, 1, 26)) for x in (764, 824)]
def titulo(c, t, a0, n, s1, s2, cor):
    k = pr(t, a0, a0+.35)
    if k: s = ob(k, 1.3); c.save(); c.translate(505, 400); c.scale(s, s); c.rotate(-1.5); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-425, -130, 425, 136), 40, 40)); sombra(c, q); c.drawPath(q, P(cor)); tx(c, s1, 0, 6, 122, 800, CREAM if cor != MUST else DARK, -.045, 'c'); tx(c, s2, 0, 90, 58, 700, MUST if cor != MUST else TERRA, al='c'); c.restore()
def cartao(c, t, a0, l1, l2, a1, y0=1318):
    a = pr(t, a0, a0+.25)*(1-pr(t, a1, a1+.2))
    if a: d = 40*(1-oc(a)); rr(c, 80, y0+d, 850, 200, 38, P(PAPER, a)); tx(c, l1, 124, y0+84+d, min(62, 62*760/tw(l1, 62, 700)), 700, BROWN, a=a); tx(c, l2, 124, y0+160+d, min(66, 66*760/tw(l2, 66)), 800, TERRA, a=a)

PX = (290, 770)
def corredor(c, t, ab=(0, 0)):
    c.drawRect(skia.Rect(0, 0, W, H), P(CREAM)); fig(c, A+'ks-rust-tone.png', 780, 460, 1700, .10, -12); c.drawRect(skia.Rect(0, 1010, W, CHAO+60), P(SAND)); c.drawRect(skia.Rect(0, 1000, W, 1020), P(TERRA)); c.drawRect(skia.Rect(0, CHAO+60, W, H), P(TERRA))
    for i in range(-6, 14): c.drawLine(540+(i*150-540)*.8, CHAO+60, 540+(i*150-540)*2.0, H, P(TERRA_D, 1, 6))
    for yy in (1400, 1570): c.drawLine(0, yy, W, yy, P(TERRA_D, 1, 6))
    for j, x in enumerate(PX):
        cor = (TERRA, '#4E6450')[j]; rr(c, x-212, 716, 424, CHAO+60-716, 14, P(DARK)); c.save(); c.clipRect(skia.Rect(x-190, 738, x+190, CHAO+60), True); c.save(); c.translate(x, 1000); c.scale(.44, .44); c.translate(-540, -960); (mesmo_quarto if j == 0 else so_seu)(c, t); c.restore(); c.restore()
        o = ab[j]; w = 380*(1-.86*o); c.drawPath(forma([(x-190, 738), (x-190+w, 738+46*o), (x-190+w, CHAO+60+34*o), (x-190, CHAO+60)]), P(mix(cor, '#170C05', .30*o)))
        if o < .5:
            k = 1-o*2; tx(c, str(j+1), x-(190-w/2), 1010, 250*k+1, 800, CREAM, al='c', a=k); c.drawCircle(x-190+w-40, 1080, 17, P(MUST, k)); rr(c, x-190+w/2-70*k, 772, 140*k, 42, 12, P(CREAM, .22*k))
def entra(t, a, j):
    """quanto a câmera já entrou na porta j"""
    return io(pr(t, a-.55, a+.25))
def cena_portas(c, t):
    ab = (oc(pr(t, E1-1.0, E1-.3)), oc(pr(t, E2-.95, E2-.3))); k1 = io(pr(t, E1-.55, E1+.3))*(1-io(pr(t, E2-1.7, E2-1.0))); k2 = io(pr(t, E2-.5, E2+.35)); ab = (ab[0]*(1-pr(t, E2-1.1, E2-.7)), ab[1])
    j, k = (0, k1) if t < E2-.8 else (1, k2)
    c.save()
    if k > 0: z = (1/.44)**k; x = PX[j]; fx, fy = lerp(x, 540, k), lerp(1000, 960, k); c.translate(fx, fy); c.scale(z, z); c.translate(-x, -1000)
    if k < 1: corredor(c, t, ab)
    c.restore()
    if k >= 1: (mesmo_quarto if j == 0 else so_seu)(c, t)
    a = 1-pr(t, E1-.7, E1-.45)
    if a > 0:
        tx(c, 'Internou.', 80, 400, 170, 800, TERRA, -.05, a=a); b = pr(t, .8, 1.1)*a; tx(c, 'Quem dorme no', 80, 520, 96, 700, DARK, a=b); tx(c, 'quarto com você?', 80, 624, 96, 800, DARK, a=b)
        q = pr(t, 2.2, 2.5)
        if q: s = ob(q, 1.4); c.save(); c.translate(505, 1440); c.scale(s*a+.001, s*a+.001); rr(c, -425, -84, 850, 168, 40, P(MUST)); tx(c, 'Depende da porta.', 0, 28, 84, 800, DARK, al='c'); c.restore()
    if E1+.2 < t < E2-1.55: titulo(c, t, E1+.3, 1, 'Enfermaria', 'quarto dividido', TERRA)
    cartao(c, t, E1+1.5, 'A mensalidade', 'costuma ser menor.', E2-1.75)
    if t > E2+.25: titulo(c, t, E2+.35, 2, 'Apartamento', 'quarto só seu', '#4E6450')
    cartao(c, t, E2+1.5, 'Mais privacidade,', 'e você paga por ela.', LEI-.3)
def lei(c, t):
    u = t-LEI; c.drawRect(skia.Rect(0, 0, W, H), P(TERRA)); fig(c, A+'ks-rust-tone.png', 300, 700, 2000, .9, 10)
    sobe(c, 'E se faltar vaga', 80, 380, 104, pr(u, .15, .55)); sobe(c, 'na enfermaria?', 80, 494, 116, pr(u, .3, .7), color=MUST)
    # corredor de baixo: a cama sai da porta 1 e vai para a 2
    c.save(); c.translate(0, -100); c.drawRect(skia.Rect(0, 700, W, 1260), P(CREAM)); c.drawRect(skia.Rect(0, 1240, W, 1290), P(PISO)); k = io(pr(u, 1.5, 2.9))
    for j, x in enumerate((180, 900)):
        cor = (TERRA_L, '#4E6450')[j]; rr(c, x-150, 760, 300, 480, 12, P(DARK)); rr(c, x-134, 776, 268, 464, 6, P(cor)); tx(c, str(j+1), x, 1000, 170, 800, CREAM, al='c')
        if j == 0: b = pr(u, .8, 1.05); c.save(); c.translate(x, 1080); c.rotate(-9); z = ob(b, 1.8) if b else .001; c.scale(z, z); rr(c, -128, -44, 256, 92, 18, P(CORAL)); tx(c, 'Lotada', 0, 22, 62, 800, PAPER, al='c'); c.restore()
    cama(c, lerp(545, 760, k), 1262-6*abs(math.sin(u*16))*(0 < k < 1), .72, True, SAGE, t)
    if 0 < k < 1: [linha(c, [(lerp(545, 760, k)-205-i*20, 1080+i*46), (lerp(545, 760, k)-320-i*30, 1080+i*46)], P(TERRA, .6, 9)) for i in range(3)]
    c.restore()
    a = pr(u, 2.6, 2.9)
    if a: s = ob(a, 1.2); c.save(); c.translate(505, 1360); c.scale(s, s); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-425, -136, 425, 150), 40, 40)); sombra(c, q); c.drawPath(q, P(MUST)); tx(c, 'Você vai para um quarto', 0, -46, 64, 700, DARK, al='c'); tx(c, 'melhor, sem', 0, 32, 78, 800, TERRA, al='c'); tx(c, 'pagar a mais.', 0, 112, 78, 800, TERRA, al='c'); c.restore()
    b = pr(u, 3.6, 3.9); tx(c, 'Está na Lei 9.656, artigo 33.', 80, 1580, 38, 'p5', SAND, 0, a=b)
def fim(c, t):
    u = t-T4; c.drawRect(skia.Rect(0, 0, W/2, H), P(TERRA)); c.drawRect(skia.Rect(W/2, 0, W, H), P('#4E6450')); fig(c, A+'ks-rust-tone.png', 540, 500, 1900, .22, 0)
    for j, x in enumerate((270, 800)):
        k = pr(u, .2+j*.15, .6+j*.15); s = ob(k, 1.4)*(1+.04*math.sin(u*4+j*math.pi)*pr(u, 1.4, 1.7))
        if k: c.save(); c.translate(x, 640); c.scale(s, s); rr(c, -160, -330, 320, 560, 14, P(DARK)); rr(c, -142, -312, 284, 542, 8, P((CORAL, SAGE)[j])); tx(c, str(j+1), 0, 40, 240, 800, PAPER, al='c'); c.drawCircle(110, 20, 15, P(MUST)); c.restore()
        tx(c, ('Enfermaria', 'Apartamento')[j], x, 960, 66, 800, CREAM, al='c', a=pr(u, .5, .8))
    k = oc(pr(u, .7, 1.05)); c.drawRect(skia.Rect(0, 1010+900*(1-k), W, H), P(CREAM)); d = 900*(1-k)
    tx(c, 'Qual é o seu?', 80, 1150+d, 128, 800, TERRA, -.045); a = pr(u, 1.2, 1.5); tx(c, 'Comenta 1 ou 2.', 80, 1240, 76, 800, DARK, a=a); b = pr(t, T4+1.55, T4+1.85); rr(c, 172, 1292, 770, 124, 62, P(SAND, b)) if b else None; campo(c, t, T4+1.6, 1354, 'O meu é o 1', 10); assina(c, 1510, DARK, pr(u, 1.7, 2.0))
def draw(c, t):
    if t < LEI+.3: cena_portas(c, t)
    if t >= LEI-.25: k = io(pr(t, LEI-.25, LEI+.25)); c.save(); c.clipRect(skia.Rect(W*(1-k), 0, W, H), True); lei(c, t); c.restore()
    if t >= T4-.25: k = io(pr(t, T4-.25, T4+.25)); c.save(); c.clipRect(skia.Rect(540-540*k, 0, 540+540*k, H), True); fim(c, t); c.restore()
def trilha(S):
    H_ = [([60, 64, 67, 71], 48), ([62, 65, 69, 72], 38), ([65, 69, 72, 76], 41), ([55, 59, 62, 65], 43)]
    S.batida(0, DUR-1.1, H_, 100, 'rhodes', .9, (0, 3, 5), True); mel = [76, 79, 83, 79, 77, 81, 84, 81]; B = .6
    for i in range(int((DUR-1.5)/B/2)): S.add(S.marimba(mel[i % 8], .9), i*B*2+B, .10, .2)
    S.add(S.pop(260, 700), 2.25, .24)
    for a in (E1, E2): S.add(S.pop(180, 90, .2), a-1.0, .3); S.add(S.whoosh(.9, 300, 4000, .6), a-.65, .16); S.add(S.sino(79, 1.4), a+.4, .18); S.add(S.pop(260, 700), a+1.55, .16)
    S.add(S.whoosh(.6, 400, 4000, .3), E2-1.75, .10); S.add(S.whoosh(.5, 400, 5000), LEI-.3, .16); S.add(S.pop(700, 120), LEI+.85, .3); [S.add(S.aro(), LEI+1.5+i*.12, .07, -.4+.07*i) for i in range(12)]; [S.add(S.marimba(n, .9), LEI+2.7+i*.09, .24) for i, n in enumerate((72, 76, 79, 84))]
    S.add(S.whoosh(.5, 400, 5000), T4-.3, .15); S.add(S.pop(300, 800), T4+.25, .22, -.4); S.add(S.pop(360, 950), T4+.4, .22, .4); [S.add(S.tecla(), T4+1.95+i*.1, .2, .2) for i in range(11)]
    [S.add(S.marimba(n, 1.5), DUR-1.1+j*.07, .28) for j, n in enumerate((60, 67, 76, 84))]; S.add(S.baixo(36, 1), DUR-1.1, .4)
# capa própria, com o essencial dentro do corte do feed
def capa(c):
    c.drawRect(skia.Rect(0, 0, 1080, 1920), P(CREAM)); c.save(); c.translate(0, 178); corredor(c, 0); c.restore()
    tx(c, 'Internou.', 540, 590, 178, 800, TERRA, -.05, 'c'); tx(c, 'Quem dorme no', 540, 708, 98, 700, DARK, al='c'); tx(c, 'quarto com você?', 540, 812, 98, 800, DARK, al='c')
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
