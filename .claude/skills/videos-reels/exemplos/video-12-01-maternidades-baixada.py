"""12/01, maternidades na Baixada. Um varal de roupinhas de bebê, uma maternidade em cada body.
python3 video-12-01-maternidades-baixada.py folha 0 1 2   prévia | python3 video-12-01-maternidades-baixada.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar CAM, RECAP, T3 e T4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 27.6; RECAP, T3, T4 = 16.9, 19.0, 24.3
CEU, MORRO1, MORRO2, MATO = '#A9BAA0', '#9BAE92', '#8A9F82', '#5E7258'
PASSO = 1080; CAM = [(0, 0, 0), (4.3, 5.0, 1), (6.2, 6.9, 2), (8.6, 9.2, 3), (10.2, 10.8, 4), (12.5, 13.1, 5), (14.8, 15.4, 6)]
MAT = [('Perinatal', 'Caxias D’Or', 'Duque de Caxias', CORAL, CREAM), ('Daniel', 'Lipp', 'Duque de Caxias', PAPER, TERRA), ('N. Sra.', 'de Fátima', 'Nova Iguaçu', MUST, DARK), ('Terezinha', 'de Jesus', 'São João de Meriti', TERRA, CREAM), ('Domingos', 'Lourenço', 'Nilópolis', PAPER, TERRA)]
GRADE = [(300, 700), (780, 700), (300, 1080), (780, 1080), (540, 1460)]
BODY = forma([(-112, -300), (0, -196, 112, -300), (196, -312), (338, -180), (252, -84), (206, -128), (216, 130), (204, 214, 112, 238), (76, 290, 72, 330), (-72, 330), (-76, 290, -112, 238), (-204, 214, -216, 130), (-206, -128), (-252, -84), (-338, -180), (-196, -312)])
GOLA = skia.Path(); GOLA.moveTo(-112, -300); GOLA.quadTo(0, -196, 112, -300)

def pregador(c, x, y):
    rr(c, x-13, y-34, 26, 74, 8, P(MUST)); rr(c, x-13, y-4, 26, 7, 2, P('#B9893E'))
def body(c, m, a=1.0):
    n1, n2, cid, cor, txt = m
    sombra(c, BODY); c.drawPath(BODY, P(cor)); esc = mix(cor, '#170C05', .16); c.drawPath(GOLA, P(esc, 1, 13)); linha(c, [(-322, -166), (-246, -92)], P(esc, 1, 9)); linha(c, [(322, -166), (246, -92)], P(esc, 1, 9))
    for x in (-34, 0, 34): c.drawCircle(x, 306, 8, P(esc))
    tx(c, n1, 0, 6, 76, 800, txt, -.035, 'c'); tx(c, n2, 0, 84, 76 if tw(n2, 76) < 400 else 70, 800, txt, -.035, 'c')
    wd = tw(cid, 34, 'p6', 0); rr(c, -wd/2-28, 132, wd+56, 62, 31, P(DARK)); tx(c, cid, 0, 175, 34, 'p6', CREAM, 0, 'c')
def lencol(c, w, h, cor, t, fase=0):
    q = skia.Path(); q.moveTo(-w/2, 0); q.lineTo(w/2, 0); q.lineTo(w/2, h)
    n = 8
    for i in range(n): x0 = w/2-w*i/n; x1 = x0-w/n; q.quadTo((x0+x1)/2, h+16*math.sin(t*2.2+i*1.9+fase), x1, h)
    q.close(); sombra(c, q); c.drawPath(q, P(cor))
    for i in range(1, 5): x = -w/2+w*i/5+8*math.sin(t*1.7+i); linha(c, [(x, 10), (x+6*math.sin(t*2+i), h-20)], P(mix(cor, '#170C05', .05), 1, 10))

def fundo(c, cam, t):
    c.drawRect(skia.Rect(0, 0, W, H), P(CEU)); c.drawCircle(850-cam*60, 330, 190, P('#C9CDA0')); c.drawCircle(850-cam*60, 330, 140, P('#DCCF96'))
    for i, (x, y, s) in enumerate([(200, 260, 1), (900, 620, .8), (1500, 200, 1.1), (2100, 520, .9), (2700, 300, 1)]):
        x = (x-cam*200+t*14) % 2900-300; [c.drawCircle(x+dx*s, y+dy*s, r*s, P('#B6C5AD')) for dx, dy, r in ((0, 0, 60), (70, -26, 74), (150, 0, 56), (76, 22, 60))]
    for k, (cor, base, alt, vel, esp) in enumerate([(MORRO1, 1500, 170, 150, 230), (MORRO2, 1640, 210, 260, 290)]):
        rng = np.random.default_rng(11+k)
        for i in range(24):
            w, h, tipo = esp*rng.uniform(.7, 1.1), alt*rng.uniform(.6, 1.3), rng.integers(0, 3); x = i*esp*.92-cam*vel-300
            if x > W+20 or x+w < -20: continue
            c.drawRect(skia.Rect(x, base-h, x+w, H), P(cor)); esc = mix(cor, '#2A180C', .10)
            if tipo == 0: c.drawPath(forma([(x-14, base-h), (x+w/2, base-h-70), (x+w+14, base-h)]), P(esc))
            elif tipo == 1: rr(c, x+w*.55, base-h-62, 74, 50, 10, P(esc)); c.drawRect(skia.Rect(x+w*.55+8, base-h-14, x+w*.55+66, base-h), P(esc))
            else: linha(c, [(x+30, base-h), (x+30, base-h-90)], P(esc, 1, 6)); linha(c, [(x+8, base-h-84), (x+52, base-h-84)], P(esc, 1, 5)); linha(c, [(x+14, base-h-66), (x+46, base-h-66)], P(esc, 1, 5))
            for j in range(2): rr(c, x+w*(.18+.42*j), base-h+44, w*.22, 54, 6, P(esc))
    c.drawRect(skia.Rect(0, 1780, W, H), P(MATO))
def corda_y(x, i0=0): u = (x % PASSO)/PASSO; return 470+34*math.sin(math.pi*u)

def varal(c, t):
    cam = chave(t, CAM); v = (chave(t+.03, CAM)-chave(t-.03, CAM))/.06; rc = io(pr(t, RECAP, RECAP+.75)); fundo(c, cam, t)
    X = lambda i: 540+(i-cam)*PASSO
    y0 = 430-rc*700
    if rc < 1:
        q = skia.Path(); q.moveTo(-20, y0); [q.lineTo(x, y0+20*math.sin((x+cam*PASSO)/PASSO*math.pi*2-math.pi/2)) for x in range(0, W+40, 30)]; c.drawPath(q, P(CREAM, 1, 9))
        for i, (w, h, cor) in enumerate([(900, 800, PAPER), (900, 640, TERRA)]):
            if abs(X(i)-540) > 1100: continue
            c.save(); c.translate(X(i), y0-6); c.rotate(-v*3.2+.8*math.sin(t*1.9+i)); lencol(c, w, h, cor, t, i)
            if i == 0:
                tx(c, 'Grávida', 0, 220, 176, 800, TERRA, -.045, 'c'); tx(c, 'e mora na Baixada?', 0, 326, 86, 700, BROWN, al='c')
                k = pr(t, 1.3, 1.7)
                if k: s = ob(k, 1.2); c.save(); c.translate(0, 560); c.scale(s, s); c.rotate(-1.5); rr(c, -392, -112, 784, 230, 40, P(CORAL)); tx(c, 'Já sabe onde o', 0, -14, 86, 800, CREAM, al='c'); tx(c, 'bebê vai nascer?', 0, 78, 86, 800, CREAM, al='c'); c.restore()
            else: tx(c, '5', -270, 470, 470, 800, MUST, -.03, 'c'); tx(c, 'maternidades', -120, 262, 78, 800, CREAM); tx(c, 'particulares', -120, 362, 78, 700, CREAM); tx(c, 'na Baixada', -120, 462, 78, 700, CREAM)
            c.restore(); [pregador(c, X(i)+dx, y0-4) for dx in (-380, 380)]
    if rc:
        for y in (560, 940, 1320):   # as três cordas do resumo
            linha(c, [(-20, y-10+(1-rc)*-900), (540, y+12+(1-rc)*-900), (1100, y-10+(1-rc)*-900)], P(CREAM, 1, 8))
    for i, m in enumerate(MAT):
        x0, (gx, gy) = X(i+2), GRADE[i]
        if rc == 0 and abs(x0-540) > 1000: continue
        k = io(pr(t, RECAP+i*.05, RECAP+.7+i*.05)); s = lerp(1.36, .54, k); x, y = lerp(x0, gx, k), lerp(y0+312*1.36, gy+22, k)
        c.save(); c.translate(x, y-312*s); c.rotate((1-k)*(-v*3.4)+1.6*math.sin(t*2.1+i*1.3)); c.translate(0, 312*s); c.scale(s, s); body(c, m); c.restore()
        for dx in (-160, 160): c.save(); c.translate(x+dx*s, y-306*s); c.scale(lerp(1, .7, k), lerp(1, .7, k)); pregador(c, 0, 0); c.restore()
    if rc: sobe(c, '5 maternidades', 80, 330, 108, pr(t, RECAP+.3, RECAP+.7), color=TERRA); sobe(c, 'na Baixada', 80, 436, 96, pr(t, RECAP+.4, RECAP+.8), color=DARK)

def meia(c, x, y, s, cor, r):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); q = forma([(-26, 0), (26, 0), (26, 66), (30, 80, 56, 90), (84, 104, 66, 132), (56, 142, 30, 142), (-10, 142), (-34, 136, -30, 100)]); c.drawPath(q, P(cor)); c.drawRect(skia.Rect(-26, 0, 26, 18), P(mix(cor, '#170C05', .18))); c.restore()
def prazo(c, t):
    u = t-T3; c.drawRect(skia.Rect(0, 0, W, H), P(TERRA)); fig(c, A+'ks-rust-tone.png', 800, 1350, 1900, .8, -12)
    sobe(c, 'Olho no prazo.', 80, 380, 118, pr(u, .1, .5)); a = pr(u, .9, 1.2)
    tx(c, 'O parto tem carência de até', 80, 520, 64, 700, SAND, a=a)
    k = pr(u, 1.3, 1.65); n = int(300*oc(pr(u, 1.3, 2.4)))
    if k: c.save(); c.translate(500, 760); s = ob(k, 1.4); c.scale(s, s); tx(c, f'{n}', -420, 70, 290, 800, MUST, -.05); tx(c, 'dias', -420+tw(str(n), 290, 800, -.05)+30, 70, 104, 800, CREAM); c.restore()
    # dez meias, uma por mês
    for r in range(2):
        y = 960+r*210; b = pr(u, 1.2, 1.5); linha(c, [(-20, y-12), (540, y+10), (1100, y-12)], P(CREAM, b, 7))
        for i in range(5):
            j = r*5+i; k = pr(u, 1.35+j*.11, 1.65+j*.11)
            if k: x = 130+i*180; yy = y-8+16*math.sin(math.pi*x/W); meia(c, x, yy, 1.02*ob(k, 1.6), [CREAM, MUST, CORAL, SAGE, SAND][j % 5], 5*math.sin(t*2.4+j)); rr(c, x-7, yy-14, 14, 34, 4, P('#B9893E', k))
    a = pr(u, 2.9, 3.25)
    if a: d = 30*(1-oc(a)); rr(c, 80, 1360+d, 850, 176, 36, P(CREAM, a)); tx(c, 'O plano vem', 122, 1436+d, 68, 700, BROWN, a=a); tx(c, 'antes da gravidez.', 122, 1508+d, 72, 800, TERRA, a=a)

def fim(c, t):
    u = t-T4; c.drawRect(skia.Rect(0, 0, W, H), P(CORAL)); fig(c, A+'ks-rust-tone.png', 250, 1250, 1900, .13, 10)
    # chupeta balançando
    c.save(); c.translate(800, 470); s = ob(pr(u, .1, .5), 1.4); c.scale(s, s); c.rotate(10*math.sin(u*3)); c.drawCircle(0, 150, 78, P(MUST, 1, 30)); c.drawOval(skia.Rect(-150, -50, 150, 90), P(CREAM)); c.drawOval(skia.Rect(-52, -30, 52, 70), P(MUST)); rr(c, -46, -170, 92, 130, 46, P(SAND)); c.restore()
    sobe(c, 'Onde o', 80, 800, 170, pr(u, .2, .6), color=PAPER, tr=-.045); sobe(c, 'seu bebê', 80, 970, 170, pr(u, .3, .7), color=PAPER, tr=-.045); sobe(c, 'nasceu?', 80, 1140, 170, pr(u, .4, .8), color=DARK, tr=-.045)
    a = pr(u, .9, 1.2); tx(c, 'Comenta a maternidade.', 80, 1280, 72, 800, DARK, a=a); campo(c, t, T4+1.2, 1380, 'Nasceu na '); assina(c, 1510, DARK, pr(u, 1.3, 1.6))

def draw(c, t):
    if t < T3+.3: varal(c, t)
    if t >= T3-.25:
        k = io(pr(t, T3-.25, T3+.25)); c.save(); c.clipRect(skia.Rect(0, 0, W, H*k), True); prazo(c, t); c.restore()
        if k < 1: linha(c, [(-20, H*k), (W+20, H*k)], P(CREAM, 1, 26))
    if t >= T4-.25:
        k = io(pr(t, T4-.25, T4+.25)); c.save(); q = skia.Path(); q.addCircle(800, 520, 2100*k); c.clipPath(q, True); fim(c, t); c.restore()
def trilha(S):
    H_ = [([60, 64, 67, 72], 48), ([57, 60, 64, 69], 45), ([53, 57, 60, 65], 41), ([55, 59, 62, 67], 43)]
    S.batida(0, DUR-1.2, H_, 104, 'caixinha', .8, (0, 2, 3, 5, 6)); B = 60/104
    mel = [79, 76, 72, 76, 79, 84, 81, 79, 77, 81, 84, 81, 79, 74, 76, 72]
    for i in range(int((DUR-1.5)/B)): S.add(S.caixinha(mel[i % 16]+12*(i % 32 > 23), 1.3), i*B, .11, -.2)
    S.add(S.pop(260, 700), 1.35, .22, .2)
    for a, b, _ in CAM[1:]: S.add(S.whoosh(b-a+.15, 400, 3600, .5), a-.05, .10); S.add(S.marimba(84, .8), b, .2)
    S.add(S.whoosh(.8, 500, 6000, .4), RECAP, .12); [S.add(S.pop(400+90*i, 1000), RECAP+.35+i*.08, .1) for i in range(5)]
    S.add(S.whoosh(.5, 300, 4000), T3-.3, .14); [S.add(S.marimba(72+[0, 2, 4, 7, 9][i % 5]+12*(i//5), .6), T3+1.35+i*.11, .16, -.4+.09*i) for i in range(10)]; S.add(S.bumbo(), T3+2.9, .4)
    S.add(S.whoosh(.5, 500, 5000), T4-.3, .13); [S.add(S.tecla(), T4+1.55+i*.07, .2, .2) for i in range(10)]
    [S.add(S.caixinha(n, 1.8), DUR-1.2+j*.08, .16) for j, n in enumerate([72, 76, 79, 84, 88])]; S.add(S.baixo(48, 1), DUR-1.2, .3)
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, 3.4)   # a capa é o quadro de 3.4 s
