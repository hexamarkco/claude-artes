"""Story do réveillon, 2 telas de 1080 x 1920. A bolsa de praia fechada na capa e, no toque, o raio-x dela.

Texto entre 250 e 1640 px de altura. O Instagram cobre o topo e o rodapé.
Motor usado: weasyprint (KIFER_MOTOR=weasyprint).
"""
import math, pathlib, random, sys
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
AT = 1920
SAIDA = pathlib.Path(__file__).resolve().parent.parent
folha = lambda cor: box(0, 0, '', f'width:{W}px;height:{AT}px;background:{cor}')
def cena(corpo, defs=''): return f'<svg class="a" style="left:0;top:0" width="{W}" height="{AT}" viewBox="0 0 {W} {AT}"><defs>{defs}</defs>{corpo}</svg>'

# ---------- a mesma bolsa nas duas telas
BOLSA = 'M44 650 Q540 700 1036 650 L968 1480 Q960 1566 872 1566 L208 1566 Q120 1566 112 1480 Z'
ALCA = 'M322 800 L322 640 C322 384 758 384 758 640 L758 800'
ALCA_T = 'M372 690 L372 610 C372 412 708 412 708 610 L708 690'

def fogo(cx, cy, r, n, cor, cor2, miolo=.3, w=9, giro=0):
    s = ''
    for k in range(n):
        a = 2 * math.pi * k / n + giro
        longo = k % 2 == 0
        r0, r1 = r * miolo * (1 if longo else 1.25), r * (.86 if longo else .6)
        c = cor if longo else cor2
        f = lambda q: (cx + q * math.cos(a), cy + q * math.sin(a))
        (x0, y0), (x1, y1), (x2, y2) = f(r0), f(r1), f(r * (1 if longo else .74))
        s += tr(f'M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}', c, w if longo else w * .75) + ci(f'{x2:.1f}', f'{y2:.1f}', w * (.85 if longo else .65), c)
    return s

def calcadao(y0, y1, c1, c2):
    """ondas do calçadão de Copacabana, em cor chapada, crescendo para perto de quem olha"""
    s = rt(0, y0, W, y1 - y0, 0, c1); y = y0 + 8; k = 0
    while y < y1 + 80:
        t = (y - y0) / (y1 - y0); esp = 34 + 46 * t; amp = 20 + 30 * t; per = 300 + 90 * t
        cima = [(x, y + amp * math.sin(2 * math.pi * x / per + k * .5)) for x in range(-20, W + 21, 10)]
        baixo = [(x, y + esp + amp * math.sin(2 * math.pi * x / per + k * .5 + .75)) for x in range(-20, W + 21, 10)]
        s += poli(cima + baixo[::-1], c2); y += esp * 2.05; k += 1
    return s

# ---------- 1. capa
def capa():
    s = pa('M0 1100 L0 720 C60 700 80 560 150 545 C215 535 235 690 300 730 C420 770 560 720 700 740 C800 640 850 600 900 640 C960 690 1010 600 1080 590 L1080 1100 Z', '#43261a')
    s += rt(0, 1000, W, 500, 0, TE)
    for x, y, l in ((0, 1080, 60), (0, 1190, 84), (0, 1300, 70), (1010, 1060, 70), (990, 1170, 90), (984, 1290, 96)): s += tr(f'M{x} {y} h{l}', RU, 9)
    s += calcadao(1440, AT, SD, DD)
    # fogos saindo da bolsa
    s += tr(ALCA_T, TE, 30)
    s += tr('M540 690 C540 600 536 560 540 470', GO, 9)
    s += fogo(540, 310, 290, 28, GO, OF, .22, 11) + fogo(140, 420, 165, 20, CL, GO, .24, 9, .1) + fogo(950, 430, 170, 20, PS, CL, .24, 9, .06)
    s += fogo(170, 120, 130, 14, PS, CL, .26, 7) + fogo(910, 130, 140, 16, CL, GO, .26, 7, .1)
    for x, y, r, c in ((60, 130, 7, GO), (1010, 180, 8, GO), (700, 60, 6, OF), (420, 40, 6, GO), (60, 560, 7, PS), (1030, 610, 7, GO)): s += ci(x, y, r, c)
    # bolsa
    s += pa(BOLSA, OF)
    s += f'<g clip-path="url(#b)">' + pa('M0 640 L44 650 Q540 700 1036 650 L1080 640 L1080 716 Q540 770 0 716 Z', GO) + pa('M0 1440 H1080 V1600 H0 Z', GO) + '</g>'
    s += tr(ALCA, RU, 34)
    for x in (322, 758): s += rt(x - 41, 770, 82, 82, 14, TE) + tr(f'M{x-20} 791 l40 40 M{x+20} 791 l-40 40', GO, 7)
    o = folha(DD) + cena(s, f'<clipPath id="b"><path d="{BOLSA}"/></clipPath>')
    o += box(0, 900, 'Vai virar o ano', f'width:{W}px;text-align:center;font:400 86px/1 Sora;letter-spacing:-.045em;color:{DD};white-space:nowrap')
    o += box(0, 990, 'na praia?', f'width:{W}px;text-align:center;font:800 184px/1.1 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    o += box(0, 1240, 'Coloca isso na bolsa<br>antes do branco.', f'width:{W}px;text-align:center;font:600 56px/1.24 Sora;letter-spacing:-.03em;color:{DD};white-space:nowrap')
    o += box(0, 1472, f'{ks(56, TE)}<span style="font:600 36px Sora;letter-spacing:-.03em;color:{DD}">Kifer Saúde</span>', f'width:{W}px;display:flex;justify-content:center;align-items:center;gap:16px;white-space:nowrap')
    return o

# ---------- 2. raio-x
def T(x, y, t, s, c, w=800, a='start', ls=-.03): return tx(x, y, t, s, c, w, a, f'{ls}em')
def P(x, y, t, s, c, w=500, a='start'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
def raiox():
    s = ''
    for k in range(1, 12): s += tr(f'M{k*90} 0 V{AT}', '#ecdcc6', 2)
    for k in range(1, 22): s += tr(f'M0 {k*90} H{W}', '#ecdcc6', 2)
    # esteira
    s += rt(0, 1566, W, 354, 0, DD) + rt(0, 1566, W, 22, 0, RU)
    for x in range(0, W + 1, 135): s += ci(x, 1790, 46, '#43261a') + ci(x, 1790, 14, CO)
    s += tr(ALCA_T, CL, 30, 'opacity=".45"') + tr(ALCA, RU, 34, 'opacity=".6"')
    s += pa(BOLSA, CL, 'opacity=".42"') + tr(BOLSA, RU, 9)
    s += tr('M50 716 Q540 768 1030 716', RU, 5, 'stroke-dasharray="20 16" opacity=".7"')
    # extras sem texto, só de fundo
    oc = tr('M0 0 C-8 60 -86 62 -92 6 Z M34 0 C42 60 120 62 126 6 Z M0 4 Q17 -14 34 4', RU, 11, 'opacity=".75"')
    s += gt(oc, 'translate(632 1150) rotate(-12)')
    chave = ci(0, 0, 34, 'none', f'stroke="{RU}" stroke-width="11"') + tr('M34 0 H122 M92 0 v26 M118 0 v26', RU, 11)
    s += gt(chave, 'translate(602 1266) rotate(18)').replace('<g ', '<g opacity=".75" ', 1)
    # celular
    cel = rt(0, 0, 410, 566, 50, DD) + rt(18, 18, 374, 530, 34, TE) + rt(150, 34, 110, 24, 12, DD) + rt(135, 524, 140, 9, 4, CL)
    cel += rt(42, 82, 326, 152, 20, GO) + icg('heartbeat', 94, 136, 72, TE) + rt(144, 112, 190, 17, 8, TE) + rt(144, 144, 124, 17, 8, RU) + rt(66, 194, 278, 14, 7, CO)
    cel += T(42, 312, 'Carteirinha', 56, OF) + T(42, 370, 'do plano', 56, OF)
    cel += P(42, 430, 'abre o app antes', 36, OF) + P(42, 474, 'de sair de casa', 36, OF)
    s += gt(cel, 'translate(98 772) rotate(-4)')
    # mapa
    m = poli([(0, 20), (160, 0), (320, 20), (480, 0), (480, 350), (320, 370), (160, 350), (0, 370)], GO)
    m += poli([(160, 0), (320, 20), (320, 370), (160, 350)], '#e3b466')
    m += tr('M44 98 C94 40 150 110 226 74 S330 44 372 78', TE, 9, 'stroke-dasharray="2 21"') + ci(44, 98, 14, TE)
    m += pa('M412 122 C364 74 364 6 412 6 C460 6 460 74 412 122 Z', TE) + tr('M412 32 v40 M392 52 h40', OF, 10)
    m += T(30, 192, 'Pronto-socorro', 53, DD) + T(30, 246, 'do seu plano', 53, DD) + P(30, 294, 'salva o endereço do', 35, DD) + P(30, 334, 'que fica mais perto', 35, DD)
    s += gt(m, 'translate(530 738) rotate(3)')
    # garrafa
    corpo = 'M76 4 H140 V28 C206 50 216 78 216 112 V340 Q216 372 184 372 H32 Q0 372 0 340 V112 C0 78 10 50 76 28 Z'
    g = rt(66, -42, 84, 48, 10, TE) + pa(corpo, OF, 'opacity=".8"') + pa('M0 116 H216 V340 Q216 372 184 372 H32 Q0 372 0 340 Z', CL, 'opacity=".6"') + tr(corpo, TE, 8)
    g += rt(-4, 142, 224, 172, 0, TE) + T(108, 212, 'Água', 66, OF, a='middle') + P(108, 254, 'em garrafa', 32, OF, a='middle') + P(108, 292, 'de plástico', 32, OF, a='middle')
    s += gt(g, 'translate(738 1168) rotate(4)')
    # documento
    d = rt(0, 0, 520, 178, 24, OF) + rt(0, 0, 520, 178, 24, 'none', f'stroke="{TE}" stroke-width="8"')
    d += rt(24, 25, 116, 128, 14, PS) + ci(82, 72, 27, RU) + pa('M38 153 C38 96 126 96 126 153 Z', RU)
    d += T(164, 82, 'Documento', 55, DD) + T(164, 138, 'com foto', 55, DD)
    s += gt(d, 'translate(168 1366) rotate(-2)')
    o = folha(CR) + cena(s)
    o += box(0, 266, 'Raio-x da bolsa', f'width:{W}px;text-align:center;font:800 124px/1.1 Sora;letter-spacing:-.04em;color:{TE};white-space:nowrap')
    o += box(0, 1622, f'{ic("prohibit", 62, GO, "bold")}<span>Em Copacabana, vidro não entra.</span>', f'width:{W}px;display:flex;justify-content:center;align-items:center;gap:20px;font:600 45px/1.2 Poppins;color:{OF};white-space:nowrap')
    return o

if __name__ == '__main__':
    for i, t in enumerate((capa(), raiox()), 1):
        fotografar(t, W, AT).save(SAIDA / f'{i:02d}.jpg', quality=94, subsampling=0)
