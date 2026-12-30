"""Artes 17 a 25, de 30/12/2026. Trocadilhos (17 a 20) e sérias (21 a 25). Uso: python3 artes_17_a_25.py [17 18 ...]

As fotos (business, pai-e-filha, luiza-whatsapp) são do site da Kifer e não ficam no repositório.
Aponte a pasta delas em KIFER_FOTOS.
"""
import sys, math, os
from base import *

FOTOS = pathlib.Path(os.environ.get('KIFER_FOTOS', RAIZ / 'fotos'))
def ft(nome):
    f = FOTOS / nome
    if not f.is_file(): raise SystemExit(f'Falta a foto {nome}. Aponte a pasta em KIFER_FOTOS.')
    return str(f)
def t1(x, y, t, s, c, w=300, ex=''): return box(x, y, t, f'font:{w} {s}px/1.1 Sora;letter-spacing:-.045em;color:{c};white-space:nowrap;{ex}')
def sub(x, y, t, c, s=52, w=500, ex=''): return box(x, y, t, f'font:{w} {s}px/1.3 Poppins;color:{c};white-space:nowrap;{ex}')
CENTRO = 'width:1080px;text-align:center;'

# ------------------------------------------------------------------ 17 plano A, plano B
def a17():
    o = folha(SD)
    g = ''
    for x in range(0, 1080, 90): g += rt(x, 0, 45, 1330, 0, '#e2ccb1')       # papel de parede
    g += rt(0, 1310, 1080, 610, 0, TE) + rt(0, 1290, 1080, 34, 0, OF)
    for k, (cor, l) in enumerate(((TE, 'A'), (RU, 'B'))):
        x = 70 + k * 316
        g += rt(x - 20, 634, 316 - 24, 660, 10, OF) + rt(x, 656, 252, 638, 4, cor)
        g += tx(x + 126, 960, l, 230, GO if k == 0 else OF) + ci(x + 222, 1040, 15, GO)
    # a terceira está aberta e a luz sai por ela
    x = 702
    g += rt(x - 20, 634, 340, 660, 10, OF) + rt(x, 656, 300, 638, 4, GO)
    g += poli([(x, 1294), (x + 300, 1294), (x + 378, 1600), (x - 190, 1600)], '#9c3f1f')
    g += poli([(x + 300, 656), (x + 378, 610), (x + 378, 1372), (x + 300, 1294)], DD) + ci(x + 324, 1000, 13, GO)
    g += icg('heart', x + 150, 880, 190, TE)
    o += g_(g)
    o += box(x, 1000, 'de<br>saúde', f'width:300px;text-align:center;font:800 72px/1 Sora;letter-spacing:-.045em;color:{TE}')
    o += t1(84, 238, 'Tem plano A, tem plano B.', 72, DD)
    o += t1(80, 330, 'E o de saúde?', 142, TE, 800)
    o += sub(84, 1396, 'Te ajudo a entender<br>antes de escolher.', OF, 52, 600)
    o += arroba(84, 1562, 88, GO)
    salvar(o, '17-plano-a-plano-b')

# ------------------------------------------------------------------ 18 caiu a rede
def a18():
    o = folha(DD)
    cx, cy = 540, 1090
    g = ci(cx, cy, 760, '#38211a')
    def arco(r, c, w_):
        a = math.radians(46)
        return tr(f'M{cx-r*math.sin(a):.1f} {cy-r*math.cos(a):.1f} A{r} {r} 0 0 1 {cx+r*math.sin(a):.1f} {cy-r*math.cos(a):.1f}', c, w_)
    g += arco(560, '#573627', 88) + arco(390, CL, 88) + arco(220, GO, 88) + ci(cx, cy - 34, 62, GO)
    # aviso de sem sinal
    g += ci(880, 640, 82, TE) + tr('M852 612 L908 668 M908 612 L852 668', OF, 20)
    o += g_(g)
    o += t1(0, 236, 'Caiu', 96, OF, 300, CENTRO) + t1(0, 330, 'a rede?', 150, GO, 800, CENTRO)
    o += sub(0, 1196, 'Rede do plano de saúde é outra.', OF, 54, 600, CENTRO)
    o += sub(0, 1284, 'São os hospitais, clínicas e<br>laboratórios que te atendem.', SD, 50, 500, CENTRO)
    o += box(0, 1494, f'<div class="f" style="justify-content:center;gap:28px">{ig(96, GO)}<span style="font:800 96px/1 Sora;letter-spacing:-.045em;color:{OF};position:relative;top:-4px">@kifer.saude</span></div>', 'width:1080px')
    salvar(o, '18-rede')

# ------------------------------------------------------------------ 19 reajuste
def a19():
    o = folha(PS)
    g = ci(1000, 1000, 560, '#eac3b1')
    # calça, com uma barra dobrada e alfinetada
    g += pa('M250 560 L830 560 L872 1500 L616 1500 L546 800 L534 800 L462 1330 L204 1330 Z', TE)
    g += rt(240, 540, 600, 82, 12, DD)
    for x in (300, 420, 640, 760): g += rt(x, 528, 24, 106, 6, RU)
    g += ci(540, 581, 20, GO) + tr('M540 622 L540 770', '#6a210c', 7)
    g += tr('M300 640 Q312 742 250 764', '#6a210c', 7) + tr('M780 640 Q768 742 836 764', '#6a210c', 7)
    g += pa('M204 1330 L462 1330 L474 1246 L208 1246Z', RU)                      # barra dobrada
    for x in (258, 336, 414): g += tr(f'M{x-22} 1302 L{x+22} 1272', OF, 7) + ci(x + 24, 1270, 12, GO)
    # fita métrica
    fita = 'M930 470 C1010 640 860 760 930 920 C1000 1080 880 1180 950 1340'
    g += tr(fita, GO, 74, 'stroke-linecap="butt"').replace('stroke-linecap="round"', '', 1)
    g += tr(fita, DD, 26, 'stroke-dasharray="5 27" stroke-linecap="butt"').replace('stroke-linecap="round"', '', 1)
    o += g_(g)
    o += t1(84, 228, 'Reajuste', 176, TE, 800)
    o += t1(88, 414, 'não é só de calça.', 78, DD)
    o += box(0, 1392, '', f'width:1080px;height:528px;background:{DD}')
    o += sub(84, 1424, 'No plano, é o aumento<br>da mensalidade.', OF, 54, 600)
    o += arroba(84, 1584, 86, GO)
    salvar(o, '19-reajuste')

# ------------------------------------------------------------------ 20 cobertura
def a20():
    o = folha(PS)
    g = ''
    for k in range(6): g += tr(f'M-60 {980+k*170} Q270 {900+k*170} 540 {980+k*170} T1140 {980+k*170}', '#e9c0ad', 44)
    # cobertura escorrendo do alto da tela
    d = 'M-20 0 L-20 850 L12 850 '
    larg = 135; fundo = [1130, 960, 1230, 900, 1080, 940, 1200, 1010]
    for k, f in enumerate(fundo):
        x0 = k * larg; x1 = x0 + larg; r = larg / 2 - 12
        d += f'L{x0+12} {f-r:.0f} A{r} {r} 0 0 0 {x1-12} {f-r:.0f} L{x1-12} 850 A12 12 0 0 1 {x1+12} 850 '
    d += 'L1080 850 L1080 0Z'
    g += pa(d, DD)
    for x, y, a, c in ((110, 690, 20, GO), (250, 760, -40, CL), (400, 680, 65, OF), (545, 770, 10, GO), (690, 690, -30, OF), (830, 760, 50, CL), (975, 690, -15, GO), (60, 830, -60, OF), (330, 900, 30, GO), (330, 1060, -45, OF), (610, 940, 15, CL), (880, 920, 70, GO), (875, 1080, -20, OF), (70, 1000, 40, CL)):
        g += gt(rt(-32, -10, 64, 20, 10, c), f'translate({x} {y}) rotate({a})')
    o += g_(g)
    o += t1(84, 238, 'Qual é a sua', 104, OF) + t1(80, 350, 'cobertura?', 176, GO, 800)
    o += sub(84, 1296, 'A do plano de saúde é tudo<br>o que ele tem que atender.', DD, 54, 600)
    o += arroba(84, 1486, 104, TE)
    salvar(o, '20-cobertura')

# ------------------------------------------------------------------ 21 sete dias úteis
def a21():
    o = folha(OF)
    o += t1(84, 238, 'Consulta básica', 88, DD) + t1(80, 336, 'em até 7 dias úteis.', 100, TE, 800)
    g = rt(84, 520, 912, 700, 36, CR) + rt(84, 520, 912, 116, 36, TE) + rt(84, 580, 912, 56, 0, TE)
    for k, l in enumerate('STQQSSD'): g += tx(149 + k * 130, 596, l, 50, OF if k < 5 else CL)
    n = 0
    for j in range(3):
        for k in range(7):
            x, y = 149 + k * 130, 726 + j * 184
            if k < 5 and n < 7:
                n += 1; ult = n == 7
                g += ci(x, y, 58, TE if ult else GO) + tx(x, y + 25, str(n), 70, OF if ult else DD)
            else: g += ci(x, y, 58, '#e8dccd') if (j < 2) else ci(x, y, 58, '#ece3d7')
    o += g_(g)
    o += sub(84, 1262, 'Pediatra, clínico, ginecologista<br>e cirurgião geral. Esse é o prazo<br>máximo que o plano tem.', DD, 50, 500)
    o += box(0, 1500, '', f'width:1080px;height:420px;background:{TE}')
    o += arroba(84, 1546, 104, GO)
    salvar(o, '21-sete-dias')

# ------------------------------------------------------------------ 22 empresa pequena
def a22():
    o = folha(DD)
    o += foto(0, 0, 1080, 1350, ft('business.png'), 1080, 0, 0,
              over=f'linear-gradient(180deg,rgba(46,26,17,.5) 0%,rgba(46,26,17,0) 14%,rgba(46,26,17,0) 50%,rgba(46,26,17,.9) 76%,{DD} 90%)')
    o += t1(84, 1010, 'Empresa pequena', 96, OF) + t1(80, 1114, 'também pode ter<br>plano de saúde.', 104, GO, 800)
    o += sub(84, 1384, 'Te explico como funciona.', OF, 50, 500)
    o += arroba(84, 1500, 100, OF, GO)
    salvar(o, '22-empresa')

# ------------------------------------------------------------------ 23 pai e filha
def a23():
    esc = DD
    o = folha(esc)
    o += foto(0, 560, 1080, 818, ft('pai-e-filha.png'), 1922, -842, 0,
              over=f'linear-gradient(180deg,{esc} 0%,rgba(46,26,17,0) 24%,rgba(46,26,17,0) 72%,{esc} 100%)')
    o += t1(84, 240, 'O plano é para quem', 86, OF) + t1(80, 336, 'você mais ama.', 126, GO, 800)
    o += sub(84, 1400, 'Vale entender cada detalhe.', OF, 54, 600)
    o += arroba(84, 1508, 100, GO)
    salvar(o, '23-quem-voce-ama')

# ------------------------------------------------------------------ 24 além do preço
def a24():
    o = folha(CL)
    g = ''
    for k in range(9): g += tr(f'M{-200+k*190} 1920 L{300+k*190} 0', '#d36e40', 60)
    # etiqueta gigante
    e = tr('M0 -390 C120 -520 300 -460 420 -550 C530 -640 560 -800 720 -860', DD, 14)
    e += pa('M-150 -500 L150 -500 L400 -300 L400 440 Q400 480 360 480 L-360 480 Q-400 480 -400 440 L-400 -300 Z', OF)
    e += ci(0, -390, 46, CL) + f'<circle cx="0" cy="-390" r="60" fill="none" stroke="{GO}" stroke-width="16"/>'
    e += tx(0, -150, 'E a rede?', 116, TE) + tx(0, 60, 'E a carência?', 104, TE) + tx(0, 270, 'E o reajuste?', 104, TE)
    for y in (-85, 125): e += tr(f'M-310 {y} L310 {y}', SD, 7, 'stroke-dasharray="2 24"')
    e += rt(-300, 340, 600, 22, 11, SD) + rt(-300, 386, 380, 22, 11, SD)
    g += gt(e, 'translate(540 985) rotate(-5) scale(.86)')
    o += g_(g)
    o += t1(84, 226, 'Olhe além', 96, DD) + t1(80, 322, 'do preço.', 156, OF, 800)
    o += box(0, 1440, '', f'width:1080px;height:480px;background:{DD}')
    o += sub(84, 1470, 'Te mostro o que comparar.', OF, 50, 500)
    o += arroba(84, 1558, 98, GO)
    salvar(o, '24-alem-do-preco')

# ------------------------------------------------------------------ 25 atrás do @ tem gente
def a25():
    o = folha(TE)
    o += kslinha(-260, 760, 1500, '#96391b', 14, 1.4)
    cx, cy, R = 540, 940, 392
    o += g_(ci(cx, cy, R + 40, TE))
    o += foto(cx - 360, cy - 360, 720, 720, ft('luiza-whatsapp.png'), 1330, -500, 0, st='border-radius:50%;')
    # anel de status, em pedaços como no WhatsApp
    g = ''; n = 5
    for k in range(n):
        a0, a1 = math.radians(k * 72 - 90 + 6), math.radians((k + 1) * 72 - 90 - 6)
        g += tr(f'M{cx+R*math.cos(a0):.1f} {cy+R*math.sin(a0):.1f} A{R} {R} 0 0 1 {cx+R*math.cos(a1):.1f} {cy+R*math.sin(a1):.1f}', GO, 24)
    o += g_(g)
    o += t1(0, 232, 'Atrás desse @', 88, OF, 300, CENTRO) + t1(0, 326, 'tem gente.', 146, GO, 800, CENTRO)
    o += sub(0, 1372, 'Sou a Luiza, corretora<br>de planos de saúde.', OF, 52, 600, CENTRO)
    o += box(0, 1536, f'<div class="f" style="justify-content:center;gap:28px">{ig(96, OF)}<span style="font:800 96px/1 Sora;letter-spacing:-.045em;color:{OF};position:relative;top:-4px">@kifer.saude</span></div>', 'width:1080px')
    salvar(o, '25-tem-gente')

A_ = {k[1:]: v for k, v in list(globals().items()) if len(k) == 3 and k[0] == 'a' and k[1:].isdigit()}
for k in (sys.argv[1:] or A_): A_[k]()
