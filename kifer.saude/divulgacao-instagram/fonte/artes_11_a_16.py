"""Artes 11 a 16, de 30/12/2026, o lote sério. Uso: python3 artes_11_a_16.py [11 12 ...]

As fotos (luiza-portrait, inicio-familia, mei-office) são do site da Kifer e não ficam no repositório.
Aponte a pasta delas em KIFER_FOTOS.
"""
import sys, math, os
from base import *

FOTOS = pathlib.Path(os.environ.get('KIFER_FOTOS', RAIZ / 'fotos'))
def ft(nome):
    f = FOTOS / nome
    if not f.is_file(): raise SystemExit(f'Falta a foto {nome}. Aponte a pasta em KIFER_FOTOS.')
    return str(f)

# ------------------------------------------------------------------ 11 decisão séria, com a Luiza
def a11():
    o = folha(DD)
    o += kslinha(420, -330, 1000, '#4a2d1e', -14, 1.4)
    o += foto(0, 560, 1080, 1360, ft('luiza-portrait.webp'), 1088, -4, 0,
              over=f'linear-gradient(180deg,{DD} 0%,rgba(46,26,17,0) 20%,rgba(46,26,17,0) 46%,rgba(46,26,17,.92) 68%,{DD} 82%)')
    o += box(84, 244, 'Plano de saúde', f'font:300 92px/1.05 Sora;letter-spacing:-.045em;color:{OF};white-space:nowrap')
    o += box(80, 340, 'é decisão séria.', f'font:800 116px/1.1 Sora;letter-spacing:-.045em;color:{GO};white-space:nowrap')
    o += box(84, 1376, 'Antes de assinar,<br>entenda comigo.', f'font:600 62px/1.22 Poppins;color:{OF};white-space:nowrap')
    o += arroba(84, 1566, 84, GO)
    salvar(o, '11-decisao-seria')

# ------------------------------------------------------------------ 12 24 horas
def a12():
    o = folha(TE)
    cx, cy = 540, 800
    m = ci(cx, cy, 640, '#7a2710')
    for k in range(60):           # marcação de relógio, tom sobre tom
        a = math.radians(k * 6); r1 = 520 if k in (10, 15, 20, 40, 45, 50) else 572      # curtas onde passa texto
        m += tr(f'M{cx+r1*math.sin(a):.1f} {cy-r1*math.cos(a):.1f} L{cx+606*math.sin(a):.1f} {cy-606*math.cos(a):.1f}', '#95381b', 18 if k % 5 == 0 else 8)
    o += g_(m)
    o += box(0, 262, 'Urgência e emergência', f'width:1080px;text-align:center;font:600 56px/1.2 Poppins;color:{OF}')
    o += box(0, 372, '24', f'width:1080px;text-align:center;font:800 690px/1 Sora;letter-spacing:-.06em;text-indent:-.06em;color:{GO}')
    o += box(0, 988, 'horas', f'width:1080px;text-align:center;font:800 190px/1.1 Sora;letter-spacing:-.045em;color:{OF}')
    o += box(90, 1240, 'É a carência máxima que o plano pode exigir nesses casos.', f'width:900px;text-align:center;font:500 54px/1.32 Poppins;color:{OF}')
    o += box(0, 1476, 'Te explico os detalhes no Instagram', f'width:1080px;text-align:center;font:500 42px/1.2 Poppins;color:{GO}')
    o += box(0, 1550, f'<div class="f" style="justify-content:center;gap:28px">{ig(92, OF)}<span style="font:800 92px/1 Sora;letter-spacing:-.045em;color:{OF};position:relative;top:-4px">@kifer.saude</span></div>', 'width:1080px')
    salvar(o, '12-24-horas')

# ------------------------------------------------------------------ 13 cuidar de quem cuidou
def a13():
    ceu = '#ecc8a6'
    o = folha(ceu)
    o += foto(0, 470, 1080, 1450, ft('inicio-familia.jpg'), 1088, -4, 0,
              over=f'linear-gradient(180deg,{ceu} 0%,rgba(236,200,166,0) 17%,rgba(46,26,17,0) 44%,rgba(46,26,17,.84) 66%,rgba(46,26,17,.95) 82%,{DD} 100%)')
    o += box(84, 240, 'Cuidar de quem', f'font:300 92px/1.05 Sora;letter-spacing:-.045em;color:{DD};white-space:nowrap')
    o += box(80, 336, 'cuidou de você.', f'font:800 118px/1.1 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    o += box(84, 1420, 'Começa por entender<br>o plano de saúde.', f'font:600 58px/1.24 Poppins;color:{OF};white-space:nowrap')
    o += arroba(84, 1588, 82, GO)
    salvar(o, '13-cuidar')

# ------------------------------------------------------------------ 14 o contrato
def a14():
    o = folha(GO)
    o += g_(poli([(0, 1180), (1080, 820), (1080, 1920), (0, 1920)], '#e0b466'))
    o += box(84, 240, 'O importante', f'font:300 104px/1.05 Sora;letter-spacing:-.05em;color:{DD};white-space:nowrap')
    o += box(80, 344, 'está no contrato.', f'font:800 112px/1.1 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    p = rt(100, 540, 880, 860, 18, OF)
    p += rt(160, 606, 360, 34, 8, DD) + rt(160, 662, 220, 18, 9, '#d9c9b8')
    larg = [760, 700, 740, 520, None, None, 760, 690, 730, 430]
    y = 736
    for w_ in larg:
        if w_ is None: y += 62; continue
        p += rt(160, y, w_, 18, 9, '#dccdbd'); y += 44
    o += g_(p)
    # a linha que importa, marcada
    o += g_(poli([(128, 908), (962, 896), (968, 1012), (134, 1020)], GO))
    o += box(160, 918, 'prazos de carência', f'font:800 76px/1.15 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    # assinatura em branco
    o += g_(tr('M160 1310 L620 1310', DD, 5))
    o += box(160, 1326, 'assinatura', f'font:500 32px/1.2 Poppins;color:{TX}')
    c = gt(rt(0, -25, 380, 50, 0, DD) + rt(300, -25, 26, 50, 0, RU) + rt(350, -25, 90, 50, 25, DD) + poli([(0, -25), (0, 25), (-66, 7), (-66, -7)], TE) + poli([(-66, -7), (-66, 7), (-104, 0)], DD), 'translate(738 1238) rotate(-38)')
    o += g_(c)
    o += box(84, 1440, 'Eu te mostro onde olhar.', f'font:600 58px/1.2 Poppins;color:{DD};white-space:nowrap')
    o += arroba(84, 1544, 100, TE)
    salvar(o, '14-contrato')

# ------------------------------------------------------------------ 15 não existe pergunta boba
def a15():
    o = folha(CR)
    o += g_(rt(0, 1130, 1080, 790, 0, TE))
    o += box(84, 240, 'Dúvida sobre<br>plano de saúde', f'font:300 88px/1.1 Sora;letter-spacing:-.05em;color:{DD};white-space:nowrap')
    o += box(80, 440, 'se tira antes.', f'font:800 134px/1.1 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    o += foto(84, 640, 996, 690, ft('mei-office.webp'), 996, 0, -30)
    o += box(84, 1376, 'Manda a sua aqui no WhatsApp<br>ou veja as respostas no Instagram.', f'font:500 48px/1.32 Poppins;color:{OF};white-space:nowrap')
    o += arroba(84, 1546, 96, GO)
    salvar(o, '15-duvida')

# ------------------------------------------------------------------ 16 quatro palavras
def a16():
    o = folha(DD)
    o += box(84, 240, 'Quatro palavras decidem', f'font:300 70px/1.1 Sora;letter-spacing:-.045em;color:{OF};white-space:nowrap')
    o += box(84, 322, 'o seu plano de saúde.', f'font:800 70px/1.1 Sora;letter-spacing:-.045em;color:{OF};white-space:nowrap')
    L = [('Carência', TE, OF, 168), ('Rede', RU, OF, 168), ('Reajuste', CL, DD, 168), ('Coparticipação', GO, DD, 124)]
    y = 456
    for t, f, c, s_ in L:
        o += box(0, y, t, f'width:1080px;height:236px;background:{f};padding-left:80px;font:800 {s_}px/222px Sora;letter-spacing:-.045em;color:{c};white-space:nowrap')
        y += 236
    o += box(84, 1444, 'Eu explico cada uma no Instagram.', f'font:500 48px/1.2 Poppins;color:{OF};white-space:nowrap')
    o += arroba(84, 1546, 100, GO)
    salvar(o, '16-quatro-palavras')

A_ = {k[1:]: v for k, v in list(globals().items()) if len(k) == 3 and k[0] == 'a' and k[1:].isdigit()}
for k in (sys.argv[1:] or A_): A_[k]()
