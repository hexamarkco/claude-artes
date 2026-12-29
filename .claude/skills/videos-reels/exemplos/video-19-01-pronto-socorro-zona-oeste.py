"""19/01, pronto-socorro na Zona Oeste. Uma ambulância na avenida, à noite, e os hospitais nas placas.
python3 video-19-01-pronto-socorro-zona-oeste.py folha 0 1 2   prévia | python3 video-19-01-pronto-socorro-zona-oeste.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar PL, T3 e T4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 25.4; T3, T4 = 16.0, 20.4
PL = [0, 4.3, 6.5, 9.0, 11.0, 13.8, T3]   # hora em que cada placa chega; a anterior passa por cima
VERDE, VERDE_E, NOITE, ASF = '#3E5440', '#2F4131', '#2A180C', '#1D1109'; VX, VY = 540, 1010
HOSP = [('Jacarepaguá', ['Rios D’Or', 'Clínicas de Jacarepaguá']), ('Bangu', ['Hospital Bangu']), ('Campo Grande', ['Oeste D’Or', 'N. Sra. do Carmo']), ('Santa Cruz', ['Cemeru'])]

def placa(c, x, y, w, h, cor=VERDE):
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x+w, y+h), 34, 34)); sombra(c, q, 0, 14, .35); c.drawPath(q, P(cor)); c.drawRoundRect(skia.Rect(x+14, y+14, x+w-14, y+h-14), 24, 24, P(CREAM, 1, 6))
def portico(c, y):
    for x in (-60, 1140): c.drawRect(skia.Rect(x-16, y-60, x+16, VY+430), P('#6B5647'))
    for dy in (-70, -20): c.drawRect(skia.Rect(-76, y+dy, 1156, y+dy+14), P('#6B5647'))
    for i in range(16): x = -60+i*80; linha(c, [(x, y-62), (x+40, y-14)], P('#6B5647', 1, 6)); linha(c, [(x+40, y-14), (x+80, y-62)], P('#6B5647', 1, 6))
def seta(c, x, y, r, cor=CREAM):
    linha(c, [(x, y+r), (x, y-r+10)], P(cor, 1, 15)); q = skia.Path(); q.moveTo(x-r*.62, y-r*.32); q.lineTo(x, y-r); q.lineTo(x+r*.62, y-r*.32); c.drawPath(q, P(cor, 1, 15))
def conteudo(c, i, t):
    if i == 0:
        placa(c, 80, 330, 920, 440); tx(c, 'Passou mal', 136, 474, 132, 800, CREAM, -.045); tx(c, 'na Zona Oeste?', 136, 592, 112, 800, CREAM, -.045)
        k = pr(t, 1.5, 1.8); tx(c, 'Sabe para onde ir?', 136, 702, 78, 700, MUST, a=k)
    elif i == 1:
        placa(c, 80, 350, 920, 400, TERRA); tx(c, '6', 250, 668, 370, 800, MUST, -.03, 'c'); tx(c, 'prontos-', 402, 506, 104, 800, CREAM, -.04); tx(c, 'socorros', 402, 606, 104, 800, CREAM, -.04); tx(c, 'particulares', 402, 694, 74, 700, SAND)
    else:
        b, hs = HOSP[i-2]; h = 300 if len(hs) == 1 else 430; y = 770-h; placa(c, 80, y, 920, h); rr(c, 126, y+48, tw(b, 56, 700)+64, 84, 20, P(CREAM)); tx(c, b, 158, y+109, 56, 700, VERDE)
        for j, s in enumerate(hs):
            yy = y+226+j*124; cruz(c, 164, yy-30, 34, P(MUST)); sz = 90
            while tw(s, sz) > 720: sz -= 2
            tx(c, s, 226, yy, sz, 800, CREAM)
def ambulancia(c, x, y, s, t):
    c.save(); c.translate(x+5*math.sin(t*2.2), y+3*math.sin(t*19)); c.scale(s, s); c.drawOval(skia.Rect(-190, 172, 190, 212), P('#0E0703', .7))
    for sx in (-128, 128): rr(c, sx-34, 130, 68, 66, 14, P('#0E0703'))
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-170, -180, 170, 160), 38, 38)); c.drawPath(q, P(PAPER)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect(-170, 26, 170, 72), P(CORAL)); c.drawRect(skia.Rect(-170, 112, 170, 160), P(SAND_D)); c.restore()
    for sx in (-1, 1): rr(c, -136 if sx < 0 else 12, -142, 124, 104, 18, P('#4A3526')); linha(c, [((-136 if sx < 0 else 12)+24, -60), ((-136 if sx < 0 else 12)+60, -120)], P('#7A6250', 1, 9)); rr(c, sx*138-20, 82, 40, 30, 8, P(TERRA))
    c.drawLine(0, -180, 0, 112, P(SAND_D, 1, 5)); c.drawCircle(0, 48, 42, P(PAPER)); c.drawRect(skia.Rect(-11, 20, 11, 76), P(CORAL)); c.drawRect(skia.Rect(-28, 37, 28, 59), P(CORAL))
    f = int(t*5) % 2
    for sx in (-1, 1):
        on = (sx > 0) == bool(f); cor = (CORAL if sx < 0 else MUST); c.drawCircle(sx*78, -200, 120, P(cor, .30, blur=40)) if on else None; rr(c, sx*78-48, -218, 96, 40, 14, P(cor if on else mix(cor, '#170C05', .5)))
    c.restore()

def avenida(c, t, vel=1.0):
    c.drawRect(skia.Rect(0, 0, W, H), P(NOITE)); fig(c, A+'ks-rust-tone.png', 760, 420, 1700, .35, -10); c.drawCircle(880, 300, 74, P(CREAM, .92)); c.drawCircle(850, 286, 66, P(NOITE))
    for x, y, r in [(130, 280, 4), (330, 200, 3), (600, 260, 4), (700, 150, 3), (1010, 480, 4), (60, 620, 3), (460, 130, 4)]: c.drawCircle(x, y, r, P(CREAM, .5+.4*math.sin(t*3+x)))
    q = skia.Path(); q.moveTo(-20, VY+6); q.cubicTo(100, 860, 210, 820, 330, 930); q.cubicTo(420, 800, 560, 770, 680, 910); q.cubicTo(800, 830, 940, 800, W+20, VY-60); q.lineTo(W+20, VY+6); q.close(); c.drawPath(q, P('#43200F'))
    rng = np.random.default_rng(5)
    for i in range(34):   # casas ao longe, com janelas acesas
        x = i*34-20; h = rng.integers(24, 70); c.drawRect(skia.Rect(x, VY-h, x+30, VY+6), P('#351B0D')); [c.drawRect(skia.Rect(x+6+j*12, VY-h+10, x+12+j*12, VY-h+17), P(MUST, .75)) for j in range(2) if rng.random() > .4]
    c.drawRect(skia.Rect(0, VY, W, H), P('#3A2113')); c.drawPath(forma([(VX-26, VY), (VX+26, VY), (W+520, H), (-520, H)]), P(ASF))
    for s in (-1, 1): c.drawPath(forma([(VX+s*24, VY), (VX+s*27, VY), (VX+s*(W/2+500), H), (VX+s*(W/2+440), H)]), P(MUST))
    des = t*vel*2.4
    for lane in (-1, 1):   # faixas correndo
        for i in range(14):
            z0 = i+1-(des % 1); z1 = z0+.45
            if z0 < .3: continue
            a, b = 1/z0, 1/z1; Y = lambda k: VY+k*560; X = lambda k, d: VX+k*(lane*200+d); c.drawPath(forma([(X(a, -9), Y(a)), (X(a, 9), Y(a)), (X(b, 9), Y(b)), (X(b, -9), Y(b))]), P(CREAM, .85))
    for i in range(9, -1, -1):   # postes
        z = i+1-(des*.5 % 1); k = 1/z
        if k > 3: continue
        for s in (-1, 1): x = VX+s*k*760; y = VY+k*420; yt = VY-k*760; c.drawLine(x, y, x, yt, P('#5B4433', 1, max(2, 15*k))); c.drawLine(x, yt, x-s*k*130, yt-k*26, P('#5B4433', 1, max(2, 12*k))); c.drawCircle(x-s*k*140, yt-k*16, 60*k, P(MUST, .22, blur=max(1, 18*k))); c.drawCircle(x-s*k*140, yt-k*16, 17*k, P('#F6DFA8'))
def viagem(c, t):
    avenida(c, t); n = len(PL)-1
    for i in range(n-1, -1, -1):
        a, b = PL[i], PL[i+1]
        if t < a-1.1 or t > b+.1: continue
        s = 1 if i == 0 and t < 1 else lerp(.06, .97, oc(pr(t, a-.95, a+.05)))+.03*pr(t, a, b-.35)
        k = pr(t, b-.42, b+.05); s *= 1+6.5*k**2.6 if i < n-1 else 1
        c.save(); c.translate(VX, VY); c.scale(s, s); c.translate(-VX, -VY); portico(c, 470 if i > 1 and len(HOSP[i-2][1]) == 1 else 360); conteudo(c, i, t); c.restore()
    ambulancia(c, 540, 1300, 1, t)
def lista(c, t):
    u = t-T3; c.drawRect(skia.Rect(0, 0, W, H), P(VERDE_E)); fig(c, A+'ks-rust-tone.png', 860, 1500, 1900, .22, -8)
    d = 700*(1-oq(pr(u, 0, .55))); c.save(); c.translate(0, d); placa(c, 60, 250, 900, 1010); y = 344
    for i, (b, hs) in enumerate(HOSP):
        k = oc(pr(u, .35+i*.14, .65+i*.14)); c.save(); c.translate(40*(1-k), 0); tx(c, b, 116, y, 48, 700, MUST, a=k)
        for s in hs: y += 92; cruz(c, 140, y-22, 25, P(CORAL, k)); sz = min(70, 70*700/tw(s, 70)); tx(c, s, 188, y, sz, 800, CREAM, a=k)
        y += 102; c.restore()
        if i < 3: c.drawLine(116, y-64, 904, y-64, P(CREAM, .22*k, 4))
    c.restore(); k = pr(u, 1.4, 1.7)
    if k: s = ob(k, 1.2); c.save(); c.translate(510, 1390); c.scale(s, s); c.rotate(-1.5); rr(c, -430, -96, 860, 200, 40, P(CORAL)); tx(c, 'Confira se o seu plano', 0, -10, 66, 700, DARK, al='c'); tx(c, 'atende em cada um.', 0, 66, 72, 800, PAPER, al='c'); c.restore()
def fim(c, t):
    u = t-T4; c.drawRect(skia.Rect(0, 0, W, H), P(CREAM)); fig(c, A+'ks-sand.png' if __import__('os').path.exists(A+'ks-sand.png') else A+'ks-rust-tone.png', 820, 640, 1900, .16, 12)
    c.drawRect(skia.Rect(0, 640, W, 700), P(ASF)); [c.drawRect(skia.Rect((i*170-t*620) % 1360-170, 665, (i*170-t*620) % 1360-80, 675), P(CREAM)) for i in range(8)]; lado(c, lerp(-400, 330, oc(pr(u, .1, .9))), 640, t)
    sobe(c, 'Faltou o do', 80, 900, 146, pr(u, .3, .7), color=TERRA, tr=-.045); sobe(c, 'seu bairro?', 80, 1046, 146, pr(u, .4, .8), color=TERRA, tr=-.045)
    a = pr(u, .95, 1.25); tx(c, 'Comenta o hospital', 80, 1160, 72, 700, DARK, a=a); tx(c, 'e o bairro.', 80, 1242, 72, 800, DARK, a=a); campo_t(c, t); assina(c, 1510, DARK, pr(u, 1.4, 1.7))
def campo_t(c, t):
    a = pr(t, T4+1.2, T4+1.5)
    if a: rr(c, 172, 1310, 770, 124, 62, P(SAND, a))
    campo(c, t, T4+1.25, 1372, 'Faltou o hospital ')
def lado(c, x, y, t):   # ambulância de lado
    c.save(); c.translate(x, y+2*math.sin(t*20)); q = forma([(-210, -40), (-210, -250), (-190, -270), (90, -270), (112, -262), (178, -160), (240, -140), (250, -110), (250, -40)]); c.drawPath(q, P(PAPER)); c.drawPath(q, P(SAND_D, 1, 5)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect(-210, -118, 260, -78), P(CORAL)); c.restore()
    c.drawPath(forma([(70, -236), (98, -236), (146, -160), (70, -160)]), P('#4A3526')); cruz(c, -80, -188, 42, P(CORAL)); f = int(t*5) % 2; rr(c, -20, -302, 44, 30, 10, P(CORAL if f else MUST)); c.drawCircle(2, -290, 70, P(CORAL if f else MUST, .35, blur=26))
    for wx in (-120, 150): c.drawCircle(wx, -26, 48, P(DARK)); c.drawCircle(wx, -26, 20, P(SAND)); an = t*14; linha(c, [(wx-18*math.cos(an), -26-18*math.sin(an)), (wx+18*math.cos(an), -26+18*math.sin(an))], P(DARK, 1, 5))
    c.restore()
def draw(c, t):
    if t < T3+.35: viagem(c, t)
    if t >= T3-.2: k = io(pr(t, T3-.2, T3+.25)); c.save(); c.clipRect(skia.Rect(0, H*(1-k), W, H), True); lista(c, t); c.restore()
    if t >= T4-.25: k = io(pr(t, T4-.25, T4+.25)); c.save(); c.clipRect(skia.Rect(0, 0, W*k, H), True); fim(c, t); c.restore()
def trilha(S):
    H_ = [([62, 65, 69, 72], 38), ([58, 62, 65, 69], 46), ([60, 64, 67, 70], 36), ([57, 60, 64, 67], 45)]
    S.batida(0, DUR-1.1, H_, 120, 'rhodes', .8, (0, 3, 6, 7)); tt = np.arange(int(S.SR*3.2))/S.SR
    f = np.where((tt*1.25).astype(int) % 2 == 0, S.hz(81), S.hz(77)); sir = np.sin(2*np.pi*np.cumsum(f)/S.SR)*np.sin(np.pi*tt/3.2)**1.5
    S.add(sir, .1, .10, .25); S.add(sir, T4+.1, .06, -.3)
    for a in PL[1:-1]: S.add(S.whoosh(.6, 300, 6000, .8), a-.5, .2); S.add(S.marimba(86, .8), a, .28); S.add(S.marimba(93, .8), a+.12, .2)
    S.add(S.pop(260, 700), 1.5, .2); S.add(S.whoosh(.5, 400, 5000), T3-.3, .16); [S.add(S.marimba(74+[0, 3, 7, 10][i], .7), T3+.4+i*.14, .24) for i in range(4)]; S.add(S.pop(260, 760), T3+1.45, .28); S.add(S.whoosh(.5, 400, 5000), T4-.3, .15)
    [S.add(S.tecla(), T4+1.6+i*.07, .2, .2) for i in range(18)]; [S.add(S.marimba(n, 1.5), DUR-1.1+j*.07, .28) for j, n in enumerate((74, 81, 86))]; S.add(S.baixo(38, 1), DUR-1.1, .4)
# capa própria, com o essencial dentro do corte do feed
def capa(c): t = 2.62; avenida(c, t); c.save(); c.translate(0, 138); portico(c, 360); conteudo(c, 0, 3); c.restore(); ambulancia(c, 540, 1284, .92, t)
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
