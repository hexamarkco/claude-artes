"""05/01, pronto-socorro infantil na Baixada. O mercúrio do termômetro vira a linha que liga os hospitais.
python3 video-05-01-hospitais-baixada.py folha 0 1 2   prévia | python3 video-05-01-hospitais-baixada.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar T2, T3, T4, CID e HOSP."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 23.6
T2, T3, T4 = 4.2, 14.4, 19.1      # começo de cada cena
LX = 196                            # x da linha
CID = [('Duque de Caxias', 556, 5.5), ('Nova Iguaçu', 1012, 9.2), ('Nilópolis', 1350, 12.0)]
HOSP = [('Caxias D’Or', 662, 6.1), ('Mário Lioni', 780, 7.1), ('Daniel Lipp', 898, 8.0), ('Prontonil', 1118, 9.9), ('N. Sra. de Fátima', 1236, 10.8), ('Pronil', 1456, 12.6)]

def temp(t):
    k = io(pr(t, .2, 2.3)); v = lerp(36.8, 39.4, k)
    return v + (.10*math.sin(t*9)*pr(t, 2.3, 2.6))
def ytemp(v): return 700-(v-36.8)*104

def cena1(c, t):
    k = pr(temp(t), 36.8, 39.4)
    c.drawRect(skia.Rect(0, 0, W, H), P(mix(TERRA_D, TERRA_L, k)))
    fig(c, A+'ks-rust-tone.png', 760, 1290, 1900, .75, -14)
    # calor: anéis que pulsam a partir do bulbo
    for i in range(4):
        r = ((t*.55+i/4) % 1); c.drawCircle(LX, 1395, 150+r*760, P(CORAL, .20*(1-r)*k, 26))
    sh = math.sin(t*46)*7*(pr(t, 2.2, 2.3)*(1-pr(t, 2.4, 2.8))+.6*pr(t, 3.2, 3.3)*(1-pr(t, 3.35, 3.7)))
    c.save(); c.translate(sh, 0)
    # vidro
    rr(c, LX-74+10, 290+16, 148, 1130, 74, P('#3A1006', .35, blur=18)); c.drawCircle(LX+10, 1411, 132, P('#3A1006', .35, blur=18))
    v = skia.Path(); v.addRoundRect(skia.Rect.MakeXYWH(LX-74, 290, 148, 1130), 74, 74); b = skia.Path(); b.addCircle(LX, 1395, 132)
    v = skia.Op(v, b, skia.PathOp.kUnion_PathOp); c.drawPath(v, P(CREAM))
    rr(c, LX-24, 345, 48, 1000, 24, P(SAND))
    ym = ytemp(temp(t))
    rr(c, LX-24, ym, 48, 1395-ym, 24, P(CORAL)); c.drawCircle(LX, 1395, 98, P(CORAL)); c.drawCircle(LX-34, 1360, 20, P('#F0A488'))
    for i in range(32*2, 40*2+1):
        y = ytemp(i/2); g = i % 2 == 0; linha(c, [(LX+(40 if g else 50), y), (LX+66, y)], P(TERRA, .9 if g else .5, 5))
    # etiqueta da temperatura
    bx = LX+96; rr(c, bx+18, ym-44, 214, 88, 24, P(DARK)); q = skia.Path(); q.moveTo(bx-6, ym); q.lineTo(bx+24, ym-22); q.lineTo(bx+24, ym+22); q.close(); c.drawPath(q, P(DARK))
    tx(c, ('%.1f' % temp(t)).replace('.', ',')+'°', bx+126, ym+20, 58, 700, MUST, 0, 'c')
    c.restore()
    X = 372
    tx(c, 'Filho com', X, 850, 92, 700); tx(c, 'febre', X-8, 1018, 214, 800, MUST, -.05)
    a = pr(t, 1.0, 1.3); d = 30*(1-oc(a)); tx(c, 'e você na', X, 1136+d, 92, 700, a=a); tx(c, 'Baixada.', X, 1240+d, 112, 800, a=a)
    kk = pr(t, 2.25, 2.65)
    if kk:
        c.save(); c.translate(X+300, 1385); s = ob(kk, 1.3); c.scale(s, s); c.rotate(-2)
        rr(c, -310, -62, 640, 124, 30, P(CREAM)); tx(c, 'Sabe para onde correr?', 10, 18, 52, 800, TERRA, al='c'); c.restore()

def mapa(c, dx=0, a=1.0):
    c.save(); c.translate(0, dx)
    ru = [[(-40, 330), (420, 470), (760, 420), (1130, 560)], [(-40, 900), (330, 820), (640, 980), (1130, 860)], [(-40, 1500), (400, 1400), (800, 1530), (1130, 1430)],
          [(520, -20), (470, 420), (640, 980), (560, 1420), (660, 1960)], [(900, -20), (830, 440), (930, 900), (860, 1500), (960, 1960)], [(640, 980), (880, 1180), (1130, 1220)], [(-40, 1180), (300, 1130), (600, 1240), (860, 1500)], [(300, 1960), (400, 1400), (330, 820)], [(-40, 120), (510, 180), (1130, 90)], [(-40, 1740), (620, 1720), (1130, 1800)]]
    for r in ru: linha(c, r, P('#EDE2CE', a, 30))
    q = skia.Path(); q.moveTo(1130, 640); q.cubicTo(930, 700, 980, 1000, 780, 1080); q.cubicTo(620, 1150, 760, 1330, 1130, 1330); c.drawPath(q, P('#E6E3CF', a, 70)); c.restore()

def yfio(t):  # até onde a linha já desceu
    ks = [(T2+.1, 500)]+sorted([(z, y) for _, y, z in CID+HOSP])+[(T3, HOSP[-1][1])]
    if t <= ks[0][0]: return 500
    for (a, y0), (b, y1) in zip(ks, ks[1:]):
        if t < b: return lerp(y0, y1, io(pr(t, a, b)))
    return HOSP[-1][1]

def cena2(c, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(CREAM)); mapa(c, -26*pr(t, T2, T3))
    k = pr(t, T2+.07, T2+.45)
    sobe(c, '6 hospitais com', 80, 335, 104, k, color=TERRA); sobe(c, 'pronto-socorro infantil', 80, 438, 81, pr(t, T2+.17, T2+.55), color=TERRA)
    yf = yfio(t); linha(c, [(LX, 510), (LX, max(510, yf))], P(CORAL, 1, 30))
    for n, y, t0 in CID:
        k = pr(t, t0, t0+.3)
        if k:
            wd = tw(n, 36, 'p6', 0); c.save(); c.translate(LX-4, y); c.scale(ob(k, 1.2), ob(k, 1.2)); rr(c, -36, -36, wd+72, 72, 36, P(BROWN)); tx(c, n, 0, 12, 36, 'p6', CREAM, 0); c.restore()
    for n, y, t0 in HOSP:
        k = pr(t, t0, t0+.35)
        if not k: continue
        g = pr(t, t0, t0+.7); c.drawCircle(LX, y, 40+70*oc(g), P(CORAL, .5*(1-g), 10))
        s = ob(k, 2.2); c.drawCircle(LX, y, 46*s, P(TERRA)); c.drawCircle(LX, y, 36*s, P(PAPER)); cruz(c, LX, y, 21*s, P(CORAL))
        c.save(); c.translate(-46*(1-oc(k)), 0); tx(c, n, LX+80, y+29, 87, 800, DARK, -.035, a=k*1.6); c.restore()
    if yf < HOSP[-1][1] and t > T2+.15: c.drawCircle(LX, yf, 24, P(CORAL)); c.drawCircle(LX, yf, 11, P(CREAM))

RED = [(300, 940), (560, 900), (820, 960), (330, 1180), (590, 1150), (800, 1230)]
PL = [('Plano A', CORAL, [(150, 780), (300, 940), (560, 900), (800, 1230), (930, 1330)]), ('Plano B', MUST, [(540, 780), (560, 900), (330, 1180), (200, 1330)]), ('Plano C', SAGE, [(930, 780), (820, 960), (590, 1150), (560, 1330)])]
def fio(pts, r=60):
    q = skia.Path(); q.moveTo(*pts[0])
    for i in range(1, len(pts)-1): q.arcTo(*pts[i], *pts[i+1], r)
    q.lineTo(*pts[-1]); return q
def cena3(c, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(DARK)); fig(c, A+'ks-rust-tone.png', 250, 1180, 1900, .16, 12)
    sobe(c, 'Cada plano tem', 80, 420, 104, pr(t, T3+.1, T3+.5)); sobe(c, 'a sua rede.', 80, 546, 132, pr(t, T3+.2, T3+.6), color=MUST)
    for i, (n, cr, pts) in enumerate(PL):
        t0 = T3+.45+i*.45; k = io(pr(t, t0, t0+.95)); q = fio(pts)
        if not k: continue
        c.drawPath(parte(q, k), P(cr, 1, 24))
        if k == 1:
            z = (t-t0-.95)*.42 % 1; u = ponta(q, .04+.94*z); e = math.sin(math.pi*z)**.4; c.drawCircle(u.x(), u.y(), 21*e, P(DARK)); c.drawCircle(u.x(), u.y(), 14*e, P(CREAM))
        x, y = pts[0]; wd = tw(n, 38, 'p6', 0)
        kk = ob(pr(t, t0, t0+.25), 1.2); xc = max(80+wd/2+30, min(1000-wd/2-30, x)); c.save(); c.translate(xc, y-40); c.scale(kk, kk); rr(c, -wd/2-30, -38, wd+60, 76, 38, P(cr)); tx(c, n, 0, 13, 38, 'p6', DARK, 0, 'c'); c.restore()
    for i, (x, y) in enumerate(RED):
        k = ob(pr(t, T3+.25+i*.05, T3+.55+i*.05), 1.6)
        if k > 0: c.drawCircle(x, y, 40*k, P(DARK)); c.drawCircle(x, y, 34*k, P(PAPER)); cruz(c, x, y, 20*k, P(TERRA))
    a = pr(t, T3+2.0, T3+2.35)
    tx(c, 'Veja na legenda', 80, 1440, 60, 700, CREAM, a=a); tx(c, 'como conferir a sua.', 80, 1510, 60, 700, CREAM, a=a)
    if a:
        y = 1450+12*math.sin(t*7); linha(c, [(880, y-60), (880, y+48)], P(MUST, a, 16)); linha(c, [(836, y+6), (880, y+50), (924, y+6)], P(MUST, a, 16))

def balao():
    x0, y0, x1, y1, r = 80, 400, 1000, 1010, 90; q = skia.Path(); q.moveTo(290, y1)
    q.lineTo(x0+r, y1); q.arcTo(x0, y1, x0, y1-r, r); q.lineTo(x0, y0+r); q.arcTo(x0, y0, x0+r, y0, r); q.lineTo(x1-r, y0); q.arcTo(x1, y0, x1, y0+r, r)
    q.lineTo(x1, y1-r); q.arcTo(x1, y1, x1-r, y1, r); q.lineTo(420, y1); q.lineTo(230, 1150); q.close(); return q
def cena4(c, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(CORAL)); fig(c, A+'ks-rust-tone.png', 820, 520, 2000, .13, -10)
    q = balao(); k = io(pr(t, T4, T4+.6)); f = oc(pr(t, T4+.35, T4+.65))
    if f: 
        c.save(); c.translate(14, 18); c.drawPath(q, P(TERRA_D, .35*f, blur=16)); c.restore(); c.drawPath(q, P(PAPER, f))
    c.drawPath(parte(q, k), P(TERRA, 1, 26))
    sobe(c, 'Faltou', 160, 660, 190, pr(t, T4+.35, T4+.75), color=TERRA, tr=-.045); sobe(c, 'algum?', 160, 860, 190, pr(t, T4+.45, T4+.85), color=TERRA, tr=-.045)
    a = pr(t, T4+.75, T4+1.05); dy = 24*(1-oc(a))
    tx(c, 'Comenta o hospital que', 80, 1262+dy, 70, 800, DARK, a=a); tx(c, 'atendeu bem o seu filho.', 80, 1342+dy, 70, 800, DARK, a=a)
    # campo de comentário
    b = pr(t, T4+1.0, T4+1.3)
    if b:
        y = 1450+20*(1-oc(b)); c.drawCircle(122, y, 42, P(CREAM, b)); fig(c, A+'ks-rust.png', 122, y, 54, b)
        rr(c, 184, y-46, 740, 92, 46, P(CREAM, b)); s = 'O hospital é o '; n = int(len(s)*pr(t, T4+1.5, T4+2.4)); wd = tx(c, s[:n], 222, y+14, 40, 'p5', BROWN, 0, a=b) if n else 0
        if int(t*2.6) % 2 == 0 or t < T4+2.4: linha(c, [(228+wd, y-20), (228+wd, y+20)], P(CORAL, b, 5))
        pu = 1+.10*max(0, math.sin((t-T4)*6))*pr(t, T4+2.5, T4+2.8); c.save(); c.translate(870, y); c.scale(pu, pu); c.drawCircle(0, 0, 36, P(TERRA, b)); z = skia.Path(); z.moveTo(-13, -15); z.lineTo(19, 0); z.lineTo(-13, 15); z.lineTo(-6, 0); z.close(); c.drawPath(z, P(CREAM, b)); c.restore()
    assina(c, 1600, DARK, pr(t, T4+1.0, T4+1.3))

def draw(c, t):
    if t < T2: cena1(c, t)
    k = io(pr(t, T2-.3, T2+.12))
    if 0 < k < 1 or T2 <= t < T3:     # o bulbo abre em creme e vira o mapa
        c.save(); q = skia.Path(); q.addCircle(LX, 1395, 98+k*1750); c.clipPath(q, True); cena2(c, t); c.restore()
        if k < 1: c.drawCircle(LX, 1395, 98+k*1750, P(CORAL, 1, 46*(1-k)+1)); y = lerp(ytemp(temp(t)), 480, k); linha(c, [(LX, y), (LX, lerp(1395, 500, k))], P(CORAL, 1, lerp(48, 30, k)))
    if t >= T3-.25:
        k = io(pr(t, T3-.25, T3+.15)); c.save(); c.clipRect(skia.Rect(0, H*(1-k), W, H), True)
        if t < T4: cena3(c, t)
        c.restore()
        if k < 1: linha(c, [(-20, H*(1-k)), (W+20, H*(1-k))], P(CORAL, 1, 30))
    if t >= T4-.2:
        k = io(pr(t, T4-.2, T4+.2)); c.save(); c.clipRect(skia.Rect(W*(1-k), 0, W, H), True); cena4(c, t); c.restore()
        if k < 1: linha(c, [(W*(1-k), -20), (W*(1-k), H+20)], P(MUST, 1, 30))
def trilha(S):
    for a in (0, .8, 1.5, 2.05, 2.5, 2.95, 3.4, 3.8): S.add(S.bumbo(46), a, .5); S.add(S.bumbo(42), a+.16, .3)
    S.add(S.sobe(57, 76, 2.1), .2, .06); [S.add(S.bip(), 2.35+i*.15, .08, .2) for i in range(3)]; S.add(S.pop(260, 620), 2.3, .18, .3); S.add(S.whoosh(.7, 300, 5000, .7), T2-.45, .16)
    H = [([60, 64, 67, 71], 48), ([57, 60, 64, 67], 45), ([53, 57, 60, 64], 41), ([55, 59, 62, 65], 43)]
    S.batida(T2+.1, DUR-1.1, H, 116)
    for i, (_, _, a) in enumerate(HOSP): S.add(S.marimba([72, 74, 76, 79, 81, 84][i], 1.0), a, .30, .1); S.add(S.pop(400, 1100), a, .10, .1)
    for _, _, a in CID: S.add(S.aro(), a, .14, -.3)
    S.add(S.whoosh(.5, 400, 4500), T3-.3, .14)
    for i in range(3): S.add(S.marimba([79, 83, 86][i], .8), T3+.5+i*.45, .2, -.4+.4*i); S.add(S.whoosh(.9, 1500, 7000, .3), T3+.45+i*.45, .04, -.4+.4*i)
    S.add(S.whoosh(.5, 500, 5000), T4-.25, .13); S.add(S.pop(220, 760, .18), T4+.4, .3)
    for i in range(13): S.add(S.tecla(), T4+1.5+i*.07, .2, .2)
    [S.add(S.marimba(n, 1.6), DUR-1.0+j*.06, .2) for j, n in enumerate([72, 76, 79, 84])]; S.add(S.baixo(48, .9), DUR-1.0, .3); S.add(S.bumbo(), DUR-1.0, .4)
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, 3.6)   # a capa é o quadro de 3.6 s
