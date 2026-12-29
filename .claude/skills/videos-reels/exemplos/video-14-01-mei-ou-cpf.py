"""14/01, MEI ou pessoa física. Uma luta de boxe entre o CPF e o CNPJ que termina empatada.
python3 video-14-01-mei-ou-cpf.py folha 0 1 2   prévia | python3 video-14-01-mei-ou-cpf.py tudo   vídeo, som e capa
Os tempos seguem a narração. Com a voz gravada, basta acertar R1, R2, EMP e T4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
from cena import *
DUR = 24.6; R1, R2, EMP, T4 = 4.4, 9.4, 15.0, 19.8; S1, S2 = R1+1.7, R2+1.7   # S = o soco
CHAO = 1250

def rosto(c, cor, t, hum, olha):
    pisca = 1 if (t % 3.1) > .12 else .1
    for sx in (-52, 52):
        x = sx+olha*10
        if hum == 'tonto': linha(c, [(x-16, -22), (x+16, 10)], P(cor, 1, 9)); linha(c, [(x+16, -22), (x-16, 10)], P(cor, 1, 9))
        else:
            c.save(); c.translate(x, -6); c.scale(1, pisca); c.drawCircle(0, 0, 15, P(cor)); c.restore()
            if hum == 'bravo': s = 1 if sx > 0 else -1; linha(c, [(x-s*26, -30), (x+s*24, -48)], P(cor, 1, 10))
    q = skia.Path(); x = olha*10
    if hum == 'feliz': q.moveTo(x-40, 40); q.quadTo(x, 88, x+40, 40)
    elif hum == 'tonto': q.moveTo(x-38, 62); [q.quadTo(x-38+i*19+9.5, 62+(16 if i % 2 else -16), x-38+(i+1)*19, 62) for i in range(4)]
    else: q.moveTo(x-28, 58); q.lineTo(x+28, 58)
    c.drawPath(q, P(cor, 1, 10))
def luva(c, x, y, s, cor, d):
    """d=1 olha para a direita, d=-1 para a esquerda"""
    c.save(); c.translate(x, y); c.scale(d*s, s); q = forma([(-58, -44), (-40, -74, 14, -72), (76, -70, 76, -8), (76, 50, 14, 54), (-40, 56, -58, 34)]); sombra(c, q, 6*d, 12, .3, 10); c.drawPath(q, P(cor)); esc = mix(cor, '#170C05', .28)
    d_ = skia.Path(); d_.moveTo(-34, 6); d_.quadTo(4, 40, 40, 14); c.drawPath(d_, P(esc, 1, 9)); rr(c, -92, -40, 44, 74, 12, P(CREAM)); c.drawRect(skia.Rect(-76, -40, -66, 34), P(esc)); c.restore()
def lutador(c, x, tipo, t, hum, soco=0, apanha=0, pulo=0, a=1):
    d = 1 if tipo == 'CPF' else -1; bal = math.sin(t*5.2+(0 if d > 0 else 1.7)); x += d*(soco*150-apanha*70); y = CHAO-250-abs(bal)*14-pulo
    c.drawOval(skia.Rect(x-130, CHAO-16, x+130, CHAO+22), P('#170C05', .35)); luvac = CORAL if d > 0 else SAGE
    c.save(); c.translate(x, y); c.rotate(d*(soco*9-apanha*16)+bal*1.6)
    for sx in (-60, 60): linha(c, [(sx, 170), (sx+bal*4, 224)], P(DARK if tipo == 'CPF' else TERRA_D, 1, 26)); rr(c, sx-34, 214, 68, 32, 14, P(CREAM if tipo == 'CPF' else MUST))
    luva(c, -d*150, 60+bal*6, .82, luvac, d)
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-150, -190, 150, 180), 34, 34)); sombra(c, q)
    if tipo == 'CPF':
        c.drawPath(q, P(PAPER)); c.save(); c.clipPath(q, True); c.drawRect(skia.Rect(-150, -190, 150, -92), P(TERRA)); c.restore(); tx(c, 'CPF', 0, -118, 72, 800, CREAM, -.02, 'c')
        rosto(c, DARK, t, hum, d); [rr(c, -110+i*30, 118, 18 if i % 3 else 10, 34, 3, P(DARK, .85)) for i in range(8)]
    else:
        c.drawPath(q, P(MUST)); rosto(c, DARK, t, hum, d); rr(c, -56, 112, 112, 70, 10, P(TERRA)); c.drawCircle(36, 150, 6, P(MUST))
        # toldo
        for i in range(6): X = -186+i*62; cc = TERRA if i % 2 == 0 else CREAM; c.drawPath(forma([(X+12 if i < 3 else X+6, -216), (X+62-(6 if i < 3 else 12)+6, -216), (X+62, -112), (X, -112)]), P(cc)); c.save(); c.clipRect(skia.Rect(X, -113, X+62, -70), True); c.drawOval(skia.Rect(X, -140, X+62, -84), P(cc)); c.restore()
        rr(c, -132, -262, 264, 78, 18, P(DARK)); tx(c, 'CNPJ', 0, -202, 62, 800, CREAM, -.01, 'c')
    if apanha > .05:
        for i in range(3): an = t*5+i*2.1; est(c, 120*math.cos(an), -262+26*math.sin(an)-(50 if tipo != 'CPF' else 0), 26, MUST if tipo == 'CPF' else CREAM)
    luva(c, d*(128+soco*92), 40-soco*70-bal*8, .95+soco*.28, luvac, d); c.restore()
def est(c, x, y, r, cor, rot=0, n=5, f=.45):
    q = skia.Path()
    for i in range(n*2): an = rot-math.pi/2+i*math.pi/n; R = r if i % 2 == 0 else r*f; (q.moveTo if i == 0 else q.lineTo)(x+R*math.cos(an), y+R*math.sin(an))
    q.close(); c.drawPath(q, P(cor))

def ringue(c, t, treme=0):
    c.drawRect(skia.Rect(0, 0, W, H), P(DARK)); fig(c, A+'ks-rust-tone.png', 860, 700, 1900, .42, -14)
    for x, a in ((180, 13), (900, -13)):   # refletores
        q = forma([(x-40, -20), (x+40, -20), (x+(a*24)+330, CHAO), (x+(a*24)-330, CHAO)]); c.drawPath(q, P(MUST, .07+.02*math.sin(t*2+x)))
    for i in range(26): x = i*46-20; yy = 1010+14*math.sin(i*2.3)-abs(math.sin(t*3.2+i*1.7))*(8+treme*40); c.drawCircle(x, yy, 27, P('#1B0F06')); c.drawRect(skia.Rect(x-34, yy+20, x+34, 1100), P('#1B0F06'))
    c.drawPath(forma([(-20, 1130), (W+20, 1130), (W+120, 1400), (-120, 1400)]), P(SAND)); c.drawRect(skia.Rect(0, 1400, W, H), P(TERRA)); c.drawRect(skia.Rect(0, 1400, W, 1416), P(TERRA_D)); fig(c, A+'ks-rust-tone.png', 300, 1800, 1300, .8, 8)
    for i, cor in enumerate((CORAL, CREAM, MUST)):
        y = 840+i*92; q = skia.Path(); q.moveTo(-20, y-14); q.quadTo(540, y+20+treme*24*math.sin(t*38+i), W+20, y-14); c.drawPath(q, P(cor, 1, 13))
    for x in (34, W-34): rr(c, x-26, 780, 52, 380, 18, P(TERRA)); rr(c, x-34, 770, 68, 40, 16, P(MUST))
def placar(c, t, u0):
    k = oc(pr(t, u0, u0+.4)); y = 250-(1-k)*320; rr(c, 80, y, 850, 118, 30, P('#170C05')); c.drawRoundRect(skia.Rect.MakeXYWH(80, y, 850, 118), 30, 30, P(BROWN, 1, 5))
    tx(c, 'CPF', 124, y+78, 58, 800, CREAM); tx(c, 'CNPJ', 886, y+78, 58, 800, MUST, al='r')
    p1, p2 = (1 if t > S2+.5 else 0), (1 if t > S1+.5 else 0)
    for v, x, ts in ((p1, 410, S2+.5), (p2, 610, S1+.5)): z = 1+.7*(1-oc(pr(t, ts, ts+.45))) if v else 1; c.save(); c.translate(x, y+60); c.scale(z, z); tx(c, str(v), 0, 30, 88, 800, CORAL if v else CREAM, al='c'); c.restore()
    tx(c, 'x', 510, y+76, 48, 700, SAND_D, al='c')
def cartao(c, t, a0, l1, l2, a1=99):
    a = pr(t, a0, a0+.25)*(1-pr(t, a1, a1+.2))
    if a: d = 40*(1-oc(a)); rr(c, 80, 1318+d, 850, 206, 36, P(CREAM, a)); tx(c, l1, 122, 1402+d, 60, 700, BROWN, a=a); tx(c, l2, 122, 1484+d, 66, 800, TERRA, a=a)
def aviso(c, t, a0, n, tema):
    """placa do round: entra grande no meio e sobe para o lugar"""
    k = pr(t, a0, a0+.3); g = io(pr(t, a0+1.0, a0+1.4))
    if not k: return
    s = ob(k, 1.6); c.save(); c.translate(lerp(540, 505, g), lerp(720, 500, g)); c.scale(s*lerp(1.12, .92, g), s*lerp(1.12, .92, g)); c.rotate(-3*(1-g)); w = 400
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w, -112, w, 118), 40, 40)); sombra(c, q); c.drawPath(q, P(CORAL)); tx(c, f'Round {n}', 0, -38, 52, 700, DARK, -.01, 'c'); tx(c, tema, 0, 74, 104, 800, PAPER, -.04, 'c'); c.restore()

def luta(c, t):
    s1 = clamp(math.sin(math.pi*pr(t, S1-.18, S1+.42))); s2 = clamp(math.sin(math.pi*pr(t, S2-.18, S2+.42))); treme = max(1-pr(t, S1, S1+.5) if t >= S1 else 0, 1-pr(t, S2, S2+.5) if t >= S2 else 0)
    c.save(); c.translate(540, 960); c.scale(1+.035*min(1, treme*3), 1+.035*min(1, treme*3)); c.translate(-540+14*treme*math.sin(t*70), -960+9*treme*math.cos(t*61)); ringue(c, t, treme)
    ap1 = oc(pr(t, S1, S1+.12))*(1-io(pr(t, S1+1.9, S1+2.5))); ap2 = oc(pr(t, S2, S2+.12))*(1-io(pr(t, S2+2.2, S2+2.8)))
    h1 = 'tonto' if ap1 > .05 else 'feliz' if S2+.4 < t < EMP else 'bravo'; h2 = 'tonto' if ap2 > .05 else 'feliz' if S1+.4 < t < R2+.4 else 'bravo'
    ent = oc(pr(t, 0, .5)); lutador(c, 300-(1-ent)*140, 'CPF', t, h1, s2, ap1, (60*abs(math.sin(t*7)) if h1 == 'feliz' else 0)); lutador(c, 780+(1-ent)*140, 'CNPJ', t, h2, s1, ap2, (60*abs(math.sin(t*7)) if h2 == 'feliz' else 0))
    for S_, x in ((S1, 330), (S2, 760)):
        k = pr(t, S_, S_+.75)
        if 0 < k < 1: z = ob(min(1, k*5))*(1-pr(k, .82, 1)); c.save(); c.translate(x, 800); c.rotate(-8); c.scale(z, z); est(c, 0, 0, 250, MUST, .3, 12, .72); est(c, 0, 0, 205, PAPER, .3, 12, .72); tx(c, 'POU!', 0, 34, 104, 800, TERRA, al='c'); c.restore()
    c.restore()
    if t < R1+.1:
        a = 1-pr(t, R1-.2, R1); g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 800)], [col(DARK, .95*a), col(DARK, 0)]); q = P(DARK); q.setShader(g); c.drawRect(skia.Rect(0, 0, W, 800), q)
        if a > .3: tx(c, 'Tem MEI', 80, 380, 158, 800, CREAM, -.045, a=a); tx(c, 'e paga o plano', 80, 492, 96, 700, SAND, a=a)
        k = pr(t, .9, 1.25)
        if k: s = ob(k, 1.5); c.save(); c.translate(80, 610); c.rotate(-2); c.scale(s, s); w = tw('no CPF?', 124)+76; rr(c, 0, -76, w, 164, 36, P(CORAL, a)); tx(c, 'no CPF?', 38, 46, 124, 800, PAPER, a=a); c.restore()
        k = pr(t, 2.2, 2.5)
        if k: s = ob(k, 2); c.save(); c.translate(540, 980); c.scale(s, s); est(c, 0, 0, 120, TERRA, t*.8, 12, .8); tx(c, 'X', 0, 42, 120, 800, CREAM, al='c'); c.restore()
        cartao(c, t, 2.6, 'Vamos colocar', 'os dois no ringue.', R1-.2)
    else:
        placar(c, t, R1)
        if t < R2: aviso(c, t, R1+.05, 1, 'Mensalidade')
        elif t < EMP: aviso(c, t, R2+.05, 2, 'Reajuste')
        cartao(c, t, S1+.6, 'No CNPJ, costuma', 'ser mais baixa.', R2-.1)
        cartao(c, t, S2+.6, 'No plano individual,', 'a ANS põe um teto.', S2+2.5); cartao(c, t, S2+2.6, 'No CNPJ,', 'não tem esse teto.', EMP-.1)

def empate(c, t):
    u = t-EMP; c.drawRect(skia.Rect(0, 0, W, H), P(TERRA)); fig(c, A+'ks-rust-tone.png', 260, 620, 1900, .8, 12); placar(c, t, -9)
    sobe(c, 'Empate.', 80, 590, 190, pr(u, .15, .55), color=MUST, tr=-.05); sobe(c, 'Quem decide', 80, 730, 104, pr(u, .7, 1.05)); sobe(c, 'é o seu caso.', 80, 846, 104, pr(u, .8, 1.15))
    for i, (l1, l2) in enumerate([('CNPJ com 6 meses', 'ou mais'), ('Os hospitais', 'que você usa'), ('O tempo no', 'plano atual')]):
        k = pr(u, 1.7+i*.5, 2.0+i*.5); y = 930+i*196
        if not k: continue
        d = 60*(1-oc(k)); rr(c, 80, y+d, 850, 172, 34, P(CREAM, k)); c.drawCircle(170, y+86+d, 50, P(TERRA, k)); z = skia.Path(); z.moveTo(146, y+88+d); z.lineTo(164, y+106+d); z.lineTo(198, y+66+d); c.drawPath(parte(z, pr(u, 1.95+i*.5, 2.2+i*.5)), P(CREAM, k, 13)) if u > 1.96+i*.5 else None
        tx(c, l1, 256, y+78+d, 58, 700, BROWN, a=k); tx(c, l2, 256, y+142+d, 58, 800, TERRA, a=k)
def fim(c, t):
    u = t-T4; c.drawRect(skia.Rect(0, 0, W, H), P(MUST)); fig(c, A+'ks-rust-tone.png', 860, 1300, 2000, .10, -10)
    c.save(); c.translate(105, -330); c.scale(.8, .8); lutador(c, 350, 'CPF', t, 'feliz', pulo=30*abs(math.sin(t*6))); lutador_x(c, t); c.restore()
    sobe(c, 'Comenta', 80, 860, 160, pr(u, .3, .7), color=TERRA, tr=-.045); sobe(c, 'MEI', 80, 1060, 236, pr(u, .4, .8), color=DARK, tr=-.05)
    a = pr(u, 1.0, 1.3); tx(c, 'e eu te mando o que olhar', 80, 1160, 64, 700, DARK, a=a); tx(c, 'antes de trocar.', 80, 1236, 64, 800, DARK, a=a); campo(c, t, T4+1.4, 1366, 'MEI', 7); assina(c, 1510, DARK, pr(u, 1.5, 1.8))
def lutador_x(c, t):   # o CNPJ do final, mais claro para não sumir no fundo mostarda
    c.save(); c.translate(740, 0); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect(-164, CHAO-460, 164, CHAO-56), 44, 44)); c.restore(); lutador(c, 740, 'CNPJ', t, 'feliz', pulo=30*abs(math.sin(t*6+1)))
def draw(c, t):
    if t < EMP+.3: luta(c, t)
    if t >= EMP-.25:
        k = io(pr(t, EMP-.25, EMP+.25)); c.save(); c.clipPath(forma([(-20, -20), (W*k*1.35, -20), (W*k*1.35-300, H+20), (-20, H+20)]) if k < 1 else forma([(-20, -20), (W+20, -20), (W+20, H+20), (-20, H+20)]), True); empate(c, t); c.restore()
    if t >= T4-.25: k = io(pr(t, T4-.25, T4+.25)); c.save(); c.clipRect(skia.Rect(0, H*(1-k), W, H), True); fim(c, t); c.restore()
def trilha(S):
    H_ = [([57, 60, 64, 67], 45), ([53, 57, 60, 65], 41), ([55, 59, 62, 67], 43), ([52, 56, 59, 64], 40)]
    S.batida(0, DUR-1.1, H_, 116, 'rhodes', .85, (0, 3, 4, 6), True)
    for a in (R1, R2):
        for j in range(3 if a == R1 else 2): S.add(S.sino(88), a+.05+j*.16, .30)
    for a in (S1, S2): S.add(S.whoosh(.3, 500, 5000), a-.28, .2); S.add(S.bumbo(), a, 1.0); S.add(S.palma(), a, .5); S.add(S.pop(700, 90), a, .4); [S.add(S.palma(), a+.5+i*.09, .10, (-1)**i*.5) for i in range(14)]; S.add(S.marimba(84), a+.5, .3); S.add(S.marimba(91), a+.62, .3)
    S.add(S.pop(260, 700), .95, .25); S.add(S.bumbo(), 2.3, .7); S.add(S.whoosh(.5, 400, 5000), EMP-.3, .16); [S.add(S.sino(88), EMP+.1+j*.14, .24) for j in range(3)]
    [S.add(S.marimba(72+i*4, .8), EMP+1.75+i*.5, .3) for i in range(3)]; S.add(S.whoosh(.5, 400, 5000), T4-.3, .16); [S.add(S.tecla(), T4+1.75+i*.14, .22) for i in range(3)]
    [S.add(S.marimba(n, 1.5), DUR-1.1+j*.07, .3) for j, n in enumerate((69, 76, 81))]; S.add(S.baixo(45, 1), DUR-1.1, .4)
# capa própria, com o essencial dentro do corte do feed
def fundo_escuro(c, y1): g = skia.GradientShader.MakeLinear([skia.Point(0, 240), skia.Point(0, y1)], [col(DARK, .96), col(DARK, 0)]); q = P(DARK); q.setShader(g); c.drawRect(skia.Rect(0, 0, 1080, y1), q)
def capa(c):
    t = 3.45; c.drawRect(skia.Rect(0, 0, 1080, 1920), P(DARK)); c.save(); c.translate(0, 190); ringue(c, t); c.restore(); fundo_escuro(c, 1000)
    c.save(); c.translate(0, 190); lutador(c, 300, 'CPF', t, 'bravo'); lutador(c, 780, 'CNPJ', t, 'bravo'); c.translate(540, 990); est(c, 0, 0, 112, TERRA, .2, 12, .8); tx(c, 'X', 0, 40, 112, 800, CREAM, al='c'); c.restore()
    tx(c, 'Tem MEI', 540, 590, 176, 800, CREAM, -.045, 'c'); tx(c, 'e paga o plano', 540, 700, 98, 700, SAND, al='c')
    c.save(); c.translate(540, 806); c.rotate(-2); w = tw('no CPF?', 118)+80; rr(c, -w/2, -74, w, 156, 36, P(CORAL)); tx(c, 'no CPF?', 0, 44, 118, 800, PAPER, al='c'); c.restore()
if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)
