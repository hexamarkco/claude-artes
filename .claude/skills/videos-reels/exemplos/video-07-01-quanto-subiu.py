"""07/01, quanto subiu o seu plano. Um elevador: o andar é o reajuste, e o teto da ANS só segura quem tem plano individual.
python3 video-07-01-quanto-subiu.py folha 0 1 2   prévia | python3 video-07-01-quanto-subiu.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar T2, T3, T4, TQ e CH."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 23.6
T2, T3, T4 = 4.8, 10.4, 19.2
DX0, DX1, DY0, DY1 = 110, 970, 500, 1640      # vão da porta
TQ = T3+2.9                                   # hora em que o teto quebra
CH = T3+7.0                                   # hora em que chega em 13,48

def br(v): return ('%.2f' % v).replace('.', ',')+'%'
def painel(c, txt, seta, y=300, cor=MUST, a=1.0):
    rr(c, 250, y-92, 580, 176, 34, P('#170C05', a)); rr(c, 262, y-80, 556, 152, 26, P('#22130A', a, 4))
    wd = tw(txt, 112, 800, -.02); x = 540-(wd+92)/2
    q = skia.Path(); q.moveTo(x+32, y-48+seta); q.lineTo(x+72, y+2+seta); q.lineTo(x-8, y+2+seta); q.close(); c.drawPath(q, P(CORAL, a)); rr(c, x+20, y-6+seta, 24, 46, 4, P(CORAL, a))
    tx(c, txt, x+92, y+36, 112, 800, cor, -.02, a=a)

def parede(c):
    c.drawRect(skia.Rect(0, 0, W, H), P(TERRA))
    fig(c, A+'ks-rust-tone.png', 420, 420, 2100, .8, 10)
    c.drawRect(skia.Rect(0, 1690, W, H), P(TERRA_D)); rr(c, -10, 1676, W+20, 26, 0, P(TERRA_L))
def moldura(c):
    c.save(); c.clipRect(skia.Rect(DX0, DY0, DX1, DY1), skia.ClipOp.kDifference, True)
    parede(c); rr(c, DX0-40, DY0-40, DX1-DX0+80, DY1-DY0+100, 22, P(MUST)); rr(c, DX0-14, DY0-14, DX1-DX0+28, DY1-DY0+60, 8, P('#C99B52')); c.restore()
    c.drawRect(skia.Rect(DX0-40, DY1, DX1+40, DY1+36), P('#C99B52'))
    # botão de chamada
    rr(c, 1016, 1010, 52, 150, 26, P('#C99B52')); c.drawCircle(1042, 1052, 17, P(CORAL)); c.drawCircle(1042, 1118, 17, P(TERRA_D))

def porta(c, ab):
    """Duas folhas com a pergunta pintada. ab de 0 (fechada) a 1 (aberta)."""
    m = (DX0+DX1)/2; d = (DX1-DX0)/2*ab
    for sg in (-1, 1):
        c.save(); c.clipRect(skia.Rect(DX0, DY0, DX1, DY1)); c.translate(sg*d, 0); c.clipRect(skia.Rect(DX0, DY0, m, DY1) if sg < 0 else skia.Rect(m, DY0, DX1, DY1))
        c.drawRect(skia.Rect(DX0, DY0, DX1, DY1), P(CREAM))
        for i in range(18): c.drawRect(skia.Rect.MakeXYWH(DX0+i*48, DY0, 3, DY1-DY0), P(SAND, .55))
        tx(c, 'O seu plano', 540, 740, 118, 700, BROWN, al='c'); tx(c, 'subiu mais de', 540, 868, 104, 700, BROWN, al='c')
        tx(c, '5,11%', 540, 1110, 268, 800, TERRA, -.05, 'c'); tx(c, 'em 2026?', 540, 1262, 118, 700, BROWN, al='c')
        c.drawRect(skia.Rect(DX0, 1420, DX1, DY1), P(SAND)); fig(c, A+'ks-rust.png', 540, 1530, 180, .9)
        c.restore()
    if ab < 1:
        c.save(); c.clipRect(skia.Rect(DX0, DY0, DX1, DY1))
        for sg in (-1, 1): c.drawRect(skia.Rect.MakeXYWH(m+sg*d-(0 if sg > 0 else 6), DY0, 6, DY1-DY0), P('#B79C78'))
        c.restore()

def boleto(c, x, y, rot=0, s=1.0, rosto='ok'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rr(c, -140+10, -170+14, 280, 340, 22, P('#170C05', .3, blur=12)); rr(c, -140, -170, 280, 340, 22, P(PAPER)); rr(c, -140, -170, 280, 76, 22, P(TERRA)); c.drawRect(skia.Rect(-140, -120, 140, -94), P(TERRA))
    tx(c, 'SEU PLANO', 0, -118, 34, 800, CREAM, 0, 'c')
    e = P(DARK)
    if rosto == 'ok': c.drawCircle(-44, -30, 12, e); c.drawCircle(44, -30, 12, e); q = skia.Path(); q.addArc(skia.Rect(-30, -26, 30, 24), 20, 140); c.drawPath(q, P(DARK, 1, 9))
    else:
        for sx in (-44, 44): c.drawCircle(sx, -34, 22, P(DARK, 1, 7)); c.drawCircle(sx, -34, 8, e)
        c.drawOval(skia.Rect(-18, 2, 18, 42), e)
    w = [6, 3, 9, 4, 4, 10, 3, 6, 12, 4, 7, 3, 9, 5, 3, 8, 4, 10, 3, 6]; xx = -104
    for i, k in enumerate(w):
        if i % 2 == 0: c.drawRect(skia.Rect.MakeXYWH(xx, 74, k*1.6, 62), e)
        xx += k*1.75
    c.restore()

def yteto(t): return 620
def paredes(c, y):
    """Tudo abaixo do teto é a cabine, em terracota."""
    if y > H: return
    c.save(); c.clipRect(skia.Rect(0, max(0, y), W, H)); c.drawRect(skia.Rect(0, 0, W, H), P(TERRA)); fig(c, A+'ks-rust-tone.png', 700, y+640, 1700, .85, 0)
    for i in range(1, 4): c.drawRect(skia.Rect.MakeXYWH(i*270-3, 0, 6, H), P(TERRA_D, .6))
    rr(c, -10, y+1060, W+20, 34, 0, P(MUST)); c.drawRect(skia.Rect(0, y+1094, W, H), P(TERRA_D)); c.restore()
def cabine(c, t): c.drawRect(skia.Rect(0, 0, W, H), P(DARK)); paredes(c, yteto(0))
def teto(c, dy=0, a=1.0, n=1, trinca=0):
    y = yteto(0)+dy; rr(c, -20, y-110, W+40, 110, 0, P(MUST, a)); c.drawRect(skia.Rect(-20, y, W+20, y+16), P('#C99B52', a))
    tx(c, 'TETO DA ANS', 80, y-34, 60, 800, DARK, 0, a=a); tx(c, '5,11%', 1000, y-34, 60, 800, TERRA, -.01, 'r', a=a)
def ybol(t):  # sobe, bate no teto e quica
    b = 632+170; u = t-(T2+.75)
    if u < 0: return 2120
    if u < .35: return lerp(2120, b, (u/.35)**1.4)
    v = u-.35; am = 95*math.exp(-v*2.4); return b+abs(math.sin(v*5.2))*am
def cena2(c, t, so=False):
    if not so: cabine(c, t)
    hit = math.exp(-max(0, t-(T2+1.1))*9)*(t > T2+1.1)
    
    if not so: teto(c, -10*hit*math.cos((t-T2-1.1)*50)); boleto(c, 770, ybol(t), 5*math.sin(t*3.1), 1); painel(c, '5,11%', 0, lerp(-120, 300, ob(pr(t, T2+.6, T2+1.0), 1.0)))
    sobe(c, 'Esse foi', 80, 820, 104, pr(t, T2+.45, T2+.8)); sobe(c, 'o teto', 80, 930, 104, pr(t, T2+.53, T2+.88)); sobe(c, 'da ANS.', 80, 1040, 104, pr(t, T2+.61, T2+.96), color=MUST)
    a = pr(t, T2+1.25, T2+1.55); dy = 26*(1-oc(a))
    if a:
        rr(c, 80, 1150+dy, 850, 268, 34, P(CREAM, a)); tx(c, 'Ele só vale para plano', 124, 1262+dy, 66, 700, BROWN, a=a); tx(c, 'individual e familiar.', 124, 1354+dy, 74, 800, TERRA, a=a)

def pct(t):
    if t < TQ: return 5.11
    return lerp(5.11, 13.48, io(pr(t, TQ, CH)))
PX = 150
BAT = [(2.0, 1.45, 110), (1.35, .8, 150), (.6, 0, 210)]     # pulos do boleto contra o teto, antes de quebrar
def rachadura(c, y, n):
    rng = np.random.default_rng(4)
    for i in range(n*3):
        x = 700+rng.uniform(-60, 60); z = skia.Path(); z.moveTo(x, y+14); yy = y+14
        for j in range(4): x += rng.uniform(-46, 46); yy -= rng.uniform(16, 34); z.lineTo(x, max(y-108, yy))
        c.drawPath(z, P(DARK, 1, 6))
def cena3(c, t):
    """O poço: a régua desce, o teto quebra e o boleto para em 13,48."""
    v = pct(t); yb = 804; ent = io(pr(t, T3, T3+.4)); e = lambda q: yb-172+(v-q)*PX   # altura na tela de um percentual
    c.drawRect(skia.Rect(0, 0, W, H), P(DARK)); fig(c, A+'ks-rust-tone.png', 700, 1000+(v*40) % 60, 1700, .10, 0)
    vel = abs(pct(t+.02)-pct(t-.02))/.04
    for i in range(9): c.drawRect(skia.Rect.MakeXYWH(i*124-4, 0, 6, H), P(BROWN, .7))
    paredes(c, e(5.11)-12+max(0, t-TQ)**2*300)
    c.save(); c.translate(-220*(1-ent), 0); c.drawRect(skia.Rect(0, 0, 14, H), P(MUST))
    for i in range(0, 41):
        q = i/2; y = e(q)
        if -60 < y < H+60 and q > 0:
            linha(c, [(14, y), (90 if i % 2 == 0 else 54, y)], P(MUST, 1 if i % 2 == 0 else .6, 7))
            if i % 2 == 0: tx(c, f'{int(q)}%', 112, y+17, 48, 700, SAND, 0)
    c.restore()
    if vel > .6:   # riscos de velocidade
        rng = np.random.default_rng(3)
        for i in range(16): x = 330+rng.random()*700; y = (rng.random()*2400+t*2600) % 2400-200; linha(c, [(x, y), (x, y+60+vel*28)], P(CREAM, min(.22, vel*.03), 5))
    # teto quebrado: dois pedaços caem
    u = t-TQ; yt = e(5.11)-12
    if u < 0:
        n = sum(t > TQ-b for _, b, _ in BAT[:2]); bt = sum(math.exp(-(t-(TQ-b))*10)*math.cos((t-(TQ-b))*50)*12 for _, b, _ in BAT[:2] if t > TQ-b)
        teto(c, yt-yteto(0)-bt); rachadura(c, yt-bt, n)
    else:
        for sg in (-1, 1):
            c.save(); c.translate(sg*u*170, u*u*1500); c.rotate(0); xc = 300 if sg < 0 else 900; c.translate(xc, yt); c.rotate(sg*-u*75); c.translate(-xc, -yt)
            z = skia.Path(); z.moveTo(620, yt-140); z.lineTo(700, yt-90); z.lineTo(640, yt-50); z.lineTo(720, yt+40)
            z.lineTo(-200 if sg < 0 else 1300, yt+40); z.lineTo(-200 if sg < 0 else 1300, yt-140); z.close(); c.clipPath(z, True); teto(c, yt-yteto(0)); c.restore()
        rng = np.random.default_rng(8)
        for i in range(26):
            an = rng.uniform(-math.pi, 0); sp = rng.uniform(300, 1100); x = 700+math.cos(an)*sp*u; y = yt+math.sin(an)*sp*u+1700*u*u; r = rng.uniform(8, 24)
            c.save(); c.translate(x, y); c.rotate(u*400*rng.uniform(-1, 1)); c.drawRect(skia.Rect(-r, -r*.7, r, r*.7), P([MUST, '#C99B52', CREAM][i % 3], 1-pr(u, .7, 1.1))); c.restore()
    if t > TQ-.3:
        z = skia.Path(); y = yb-172; z.moveTo(286, y-26); z.lineTo(236, y); z.lineTo(286, y+26); z.close(); c.drawPath(z, P(CORAL, pr(t, TQ, TQ+.2))); linha(c, [(290, y), (560, y)], P(CORAL, .9*pr(t, TQ, TQ+.2), 8))
    sq = 0 if u < 0 else 14*math.sin(t*38)*min(1, vel/6)
    ch = math.exp(-max(0, t-CH)*5)*math.sin(max(0, t-CH)*22)*24 if t > CH else 0
    boleto(c, lerp(770, 700, ent)+sq*.4, lerp(ybol(t) if t < T3+.5 else yb, yb, ent)+(sum(h*math.sin(pr(t, TQ-a, TQ-b)*math.pi) for a, b, h in BAT) if u < 0 else 0)-ch, sq*.6+5*math.sin(t*3.1)*(1-ent), 1.0, 'ok' if u < -.05 else 'susto')
    # texto
    painel(c, br(v), -8*abs(math.sin(t*8)) if TQ < t < CH else 0)
    a = pr(t, T3+.3, T3+.6)
    if a:
        d = 30*(1-oc(a)); rr(c, 80, 1062+d, 850, 340, 34, P(CREAM, a)); x = pr(t, TQ+.35, TQ+.6); y = pr(t, TQ+.55, TQ+.85)
        if x < 1: tx(c, 'Nos contratos', 124, 1168+d, 80, 700, BROWN, a=a*(1-x)); tx(c, 'de até 29 vidas', 124, 1262+d, 88, 800, TERRA, a=a*(1-x)); z = pr(t, TQ-.25, TQ); tx(c, 'não tem esse teto.', 124, 1346+d, 66, 700, BROWN, a=a*z*(1-x))
        if y: tx(c, 'A média no', 124, 1168, 80, 700, BROWN, a=y); tx(c, 'começo do ano', 124, 1258, 80, 700, BROWN, a=y); tx(c, 'foi de', 124, 1344, 80, 700, BROWN, a=y)
        k = pr(t, CH-.05, CH+.25)
        if k:
            c.save(); c.translate(702, 1392); s = ob(k, 2)*(1+.03*math.sin(max(0, t-CH-.3)*5)); c.scale(s, s); c.rotate(-3); rr(c, -300, -86, 600, 172, 34, P(CORAL)); tx(c, '13,48%', 0, 54, 152, 800, CREAM, -.04, 'c'); c.restore()

BOT = ['3%', '5%', '8%', '10%', '13%', '15%', '18%', '25%', '?']
def cena4(c, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(MUST)); fig(c, A+'ks-cream.png', 860, 560, 1900, .10, -8, TERRA)
    sobe(c, 'Quanto subiu', 80, 390, 128, pr(t, T4+.1, T4+.5), color=DARK, tr=-.04); sobe(c, 'o seu?', 80, 530, 150, pr(t, T4+.2, T4+.6), color=TERRA, tr=-.045)
    k = oc(pr(t, T4+.15, T4+.6)); y0 = 610+260*(1-k)
    rr(c, 90, y0+16, 840, 680, 60, P('#7A5317', .35*k, blur=18)); rr(c, 80, y0, 850, 680, 60, P(CREAM, k)); 
    for sx in (112, 898):
        for sy in (32, 648): c.drawCircle(sx, y0+sy, 9, P(SAND_D, k))
    ordem = [1, 4, 6, 2, 7, 5, 8]; at = int((t-(T4+.75))/.24) if t > T4+.75 else -1; ac = ordem[min(at, 6)] if at >= 0 else None
    for i, s in enumerate(BOT):
        x = 80+148+(i % 3)*277; y = y0+130+(i//3)*210; kk = ob(pr(t, T4+.25+i*.03, T4+.6+i*.03), 1.3)
        if kk <= 0: continue
        on = i == ac; f = 1+.05*math.sin((t-T4)*8) if on and ac == 8 and at >= 6 else 1
        c.save(); c.translate(x, y); c.scale(kk*f, kk*f)
        if on: c.drawCircle(0, 0, 106, P(CORAL, .55, blur=16))
        c.drawCircle(0, 6, 88, P(SAND_D)); c.drawCircle(0, 0, 88, P(CORAL if on else PAPER)); c.drawCircle(0, 0, 76, P(CREAM if on else SAND, 1, 5))
        tx(c, s, 0, 24 if s != '?' else 34, 62 if s != '?' else 96, 800, CREAM if on else BROWN, -.03, 'c'); c.restore()
    a = pr(t, T4+.8, T4+1.1); dy = 24*(1-oc(a)); tx(c, 'Comenta só o número.', 80, 1412+dy, 78, 800, DARK, a=a)
    assina(c, 1510, DARK, pr(t, T4+1.0, T4+1.3))

def batida(t):
    return sum(math.exp(-(t-a)*9)*math.sin(min(1, (t-a)*14)*math.pi/2) for a in (2.4, 2.75, 3.7) if t > a)
def draw(c, t):
    if t < T2+.7:
        ab = io(pr(t, T2-.35, T2+.35))+(.075*batida(t) if t < T2-.35 else 0); z = 1+.9*io(pr(t, T2-.05, T2+.62))
        c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000)
        if ab: c.save(); c.clipRect(skia.Rect(DX0, DY0, DX1, DY1)); c.translate(540, 1000); c.scale(1/z*.0+lerp(.8, 1/z, pr(t, T2-.35, T2+.62)), lerp(.8, 1/z, pr(t, T2-.35, T2+.62))); c.translate(-540, -1000); cena2(c, t); c.restore()
        porta(c, ab); moldura(c); painel(c, br(lerp(0, 5.11, oc(pr(t, 0, 1.4)))), -8*abs(math.sin(t*6)), 330); c.restore()
        if t > T2+.55: c.saveLayerAlpha(None, int(255*pr(t, T2+.55, T2+.7))); cena2(c, t); c.restore()
    elif t < T3: cena2(c, t)
    elif t < T4+.3: cena3(c, t)
    if T3 <= t < T3+.2: c.saveLayerAlpha(None, int(255*(1-pr(t, T3, T3+.2)))); cena2(c, t, True); c.restore()
    if t >= T4-.25:    # as portas fecham e abrem no painel
        k = io(pr(t, T4-.25, T4+.15)); c.save(); c.clipRect(skia.Rect(0, 0, W/2*k, H)); cena4(c, t); c.restore(); c.save(); c.clipRect(skia.Rect(W-W/2*k, 0, W, H)); cena4(c, t); c.restore()
        if k < 1:
            for x in (W/2*k, W-W/2*k): c.drawRect(skia.Rect(x-8, 0, x+8, H), P(CREAM))
def trilha(S):
    H = [([57, 60, 64, 67], 41), ([58, 62, 65, 69], 43)]
    S.batida(0, TQ-.55, H, 120, 'rhodes', padrao=(0, 3, 5), clave=True)
    mel = [76, 77, 79, 76, 72, 74, 77, 81, 79, 76, 74, 72, 76, 79, 77, 74]
    for i in range(int((TQ-.6)/.75)): S.add(S.rhodes(mel[i % 16], .7), i*.75, .09, .25)
    for a in (2.4, 2.75, 3.7): S.add(S.bumbo(80, .25), a, .5); S.add(S.aro(), a, .2)
    S.add(S.sino(84, 1.8), T2-.38, .15); S.add(S.sino(80, 1.8), T2-.18, .10); S.add(S.whoosh(.8, 200, 1600, .5), T2-.35, .14)
    for a, g in ((T2+1.1, .34), (T2+1.7, .16), (T2+2.3, .07)): S.add(S.bumbo(95, .2), a, g); S.add(S.aro(), a, g*.4)
    for _, b, _ in BAT[:2]: S.add(S.bumbo(70, .3), TQ-b, .6); S.add(S.filt(S.noise(4800), [800, 5000], 'band')*np.exp(-np.arange(4800)/900), TQ-b, .16)
    S.add(S.bumbo(40, .7), TQ, .85); S.add(S.filt(S.noise(int(S.SR*.6)), [300, 5000], 'band')*np.exp(-S.T(.6)/.1), TQ, .32)
    for i in range(18): S.add(S.marimba(S.rng.integers(84, 100), .2), TQ+S.rng.random()*.9, .05, S.rng.uniform(-.8, .8))
    d = CH-TQ; S.add(S.sobe(48, 77, d), TQ, .075); S.add(S.whoosh(d, 300, 6000, .75), TQ, .11)
    for i in range(26): S.add(S.bip(1000+i*32, .035), TQ+.25+(d-.3)*(i/26)**.9, .035, .3)
    for i in range(int(d/.5)): S.add(S.bumbo(), TQ+.5+i*.5, .16+.02*i)
    S.add(S.sino(84, 2), CH, .20); S.add(S.bumbo(), CH, .5); S.add(S.palma(), CH, .12)
    S.batida(CH, T4-.3, H, 120, 'rhodes', .8, (0, 3, 5), True, 1)
    S.add(S.whoosh(.5, 300, 2500), T4-.25, .13); S.add(S.sino(81, 1.4), T4, .10); S.batida(T4+.1, DUR-1, H, 120, 'rhodes', .9, (0, 3, 5), True)
    for i in range(7): S.add(S.bip([880, 988, 1108, 988, 1175, 1108, 1320][i], .1), T4+.75+i*.24, .07, -.4+.13*i); S.add(S.tecla(), T4+.75+i*.24, .2)
    [S.add(S.rhodes(n, .95), DUR-1+j*.05, .10) for j, n in enumerate([57, 64, 67, 72, 76])]; S.add(S.baixo(41, .95), DUR-1, .3); S.add(S.sino(84, .95), DUR-1, .07)
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, 1.6)   # a capa é o quadro de 1.6 s
