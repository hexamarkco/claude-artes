"""Artes 04 a 10, de 29/12/2026. Uso: python3 artes_04_a_10.py [05 06 ...]

A 04 foi recusada pela Luiza (rolagem e botão Seguir não fazem sentido no status). O código fica só como registro.
"""
import sys, math
from base import *

# ------------------------------------------------------------------ 04 o dedão atleta
def a04():
    o = folha(CL)
    # telas que o dedo já rolou, tom sobre tom
    f = ''
    for x, y0, r in ((-70, -120, 0), (395, -430, 0), (860, -60, 0)):
        for k in range(5):
            y = y0 + k * 560
            f += rt(x, y, 420, 520, 34, '#d26f42') + ci(x + 58, y + 58, 28, '#c96638') + rt(x + 104, y + 44, 190, 26, 13, '#c96638') + rt(x + 30, y + 112, 360, 290, 20, '#c96638') + rt(x + 30, y + 432, 250, 24, 12, '#c96638') + rt(x + 30, y + 470, 170, 24, 12, '#c96638')
    o += g_(f)
    o += box(84, 250, 'Esse dedão já<br>rolou muita<br>tela hoje.', f'font:800 122px/1.0 Sora;letter-spacing:-.05em;color:{OF};white-space:nowrap')
    o += box(88, 650, 'Agora dá uma função para ele.', f'font:500 45px/1.3 Poppins;color:{DD};white-space:nowrap')
    # cartão do perfil
    c = rt(64, 760, 952, 236, 56, OF)
    c += ci(188, 878, 76, TE)
    o += g_(c) + box(142, 836, ks(92, GO))
    o += box(296, 818, '@kifer.saude', f'font:800 62px/1.1 Sora;letter-spacing:-.045em;color:{DD};white-space:nowrap')
    o += box(298, 896, 'Plano de saúde sem complicação', f'font:400 32px/1.2 Poppins;color:{TX};white-space:nowrap')
    o += box(882, 838, ig(82, TE))
    # botão seguir
    o += g_(rt(64, 1024, 952, 196, 56, TE))
    o += box(64, 1024, 'Seguir', f'width:952px;text-align:left;padding-left:76px;font:800 96px/184px Sora;letter-spacing:-.045em;color:{OF}')
    # mão, com o dedão apertando o botão
    cx = 700
    pele, pele2, unha = '#e8a67c', '#d18a5f', '#f7d9c6'
    g = ''
    for a in (-146, -118, -90, -62, -36):   # toque
        a_ = math.radians(a); x1, y1 = cx + 218 * math.cos(a_), 1270 + 218 * math.sin(a_)
        x2, y2 = cx + 272 * math.cos(a_), 1270 + 272 * math.sin(a_)
        g += tr(f'M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}', GO, 15)
    g += pa('M740 1560 C820 1500 960 1490 1120 1490 L1120 2000 L560 2000Z', pele2)
    for k in range(4): g += rt(842 + (0, -16, -4, 24)[k], 1500 + k * 132, 460, 120, 60, pele)
    g += pa(f'M{cx-178} 1270 C{cx-150} 1154 {cx-86} 1100 {cx} 1100 C{cx+88} 1100 {cx+152} 1158 {cx+176} 1270 C{cx+194} 1350 {cx+168} 1430 {cx+176} 1500 C{cx+190} 1640 {cx+216} 1800 {cx+190} 2000 L{cx-330} 2000 C{cx-300} 1800 {cx-226} 1660 {cx-196} 1500 C{cx-184} 1420 {cx-196} 1350 {cx-178} 1270 Z', pele)
    g += pa(f'M{cx-122} 1326 C{cx-136} 1200 {cx-104} 1142 {cx} 1142 C{cx+104} 1142 {cx+136} 1200 {cx+122} 1326 C{cx+86} 1360 {cx-86} 1360 {cx-122} 1326 Z', unha)
    # faixa de atleta
    g += pa(f'M{cx-190} 1402 C{cx-90} 1440 {cx+80} 1440 {cx+176} 1402 L{cx+177} 1502 C{cx+90} 1546 {cx-100} 1546 {cx-198} 1502 Z', TE)
    g += pa(f'M{cx-192} 1438 C{cx-90} 1478 {cx+80} 1478 {cx+174} 1438 L{cx+174} 1464 C{cx+90} 1506 {cx-100} 1506 {cx-195} 1464 Z', OF)
    # carinha cansada
    g += tr(f'M{cx-128} 1622 Q{cx-90} 1592 {cx-52} 1622', DD, 14) + tr(f'M{cx+32} 1622 Q{cx+70} 1592 {cx+108} 1622', DD, 14)
    g += pa(f'M{cx-60} 1680 Q{cx-10} 1702 {cx+42} 1680 Q{cx+36} 1764 {cx-10} 1764 Q{cx-54} 1764 {cx-60} 1680 Z', DD) + pa(f'M{cx-36} 1738 Q{cx-8} 1718 {cx+20} 1738 Q{cx+10} 1764 {cx-9} 1764 Q{cx-28} 1764 {cx-36} 1738Z', CL)
    o += g_(g)
    o += mao('ufa!', 200, 1400, 78, OF, -8)
    salvar(o, '04-dedao')

# ------------------------------------------------------------------ 05 a novela do plano
def a05():
    o = folha(TE)
    f = ''
    for j in range(15):          # papel de parede
        for i in range(8):
            x, y = i * 160 + (80 if j % 2 else 0) - 20, j * 140
            f += gt(poli([(0, -52), (40, 0), (0, 52), (-40, 0)], 'none', 'stroke="#7a2710" stroke-width="7"') + ci(0, 0, 9, '#7a2710'), f'translate({x} {y})')
    o += g_(f)
    o += box(0, 236, 'A novela do seu', f'width:1080px;text-align:center;font:300 74px/1 Sora;letter-spacing:-.045em;color:{OF}')
    o += box(0, 312, 'plano de saúde', f'width:1080px;text-align:center;font:800 118px/1.08 Sora;letter-spacing:-.045em;color:{GO}')
    t = tr('M520 610 L372 474', DD, 13) + tr('M560 610 L742 462', DD, 13) + ci(372, 474, 17, GO) + ci(742, 462, 17, GO)
    t += pa('M430 640 Q540 540 650 640Z', DD)
    t += tr('M190 1336 L152 1412', DD, 30) + tr('M890 1336 L928 1412', DD, 30)
    t += rt(60, 620, 960, 730, 84, DD) + rt(84, 644, 912, 682, 64, RU)
    t += rt(116, 676, 700, 618, 74, DD)
    # botões
    t += ci(906, 760, 54, DD) + ci(906, 760, 40, GO) + rt(900, 722, 12, 42, 6, DD, 'transform="rotate(38 906 760)"')
    t += ci(906, 900, 54, DD) + ci(906, 900, 40, GO) + rt(900, 862, 12, 42, 6, DD, 'transform="rotate(-52 906 900)"')
    for k in range(6): t += rt(850, 1010 + k * 38, 112, 16, 8, DD)
    # cena, dentro da tela
    s = rt(136, 696, 660, 578, 58, GO)
    for k in range(18):
        a, b = math.radians(k * 20), math.radians(k * 20 + 10)
        s += poli([(466, 960), (466 + 900 * math.cos(a), 960 + 900 * math.sin(a)), (466 + 900 * math.cos(b), 960 + 900 * math.sin(b))], '#e0b466')
    pele = '#c98a63'
    s += pa('M176 1300 C130 1000 170 720 466 712 C762 720 802 1000 756 1300Z', DD)                      # cabelo
    s += rt(396, 1130, 140, 200, 0, '#b0744f')
    s += pa('M262 930 C262 800 350 760 466 760 C582 760 670 800 670 930 C670 1080 590 1216 466 1216 C342 1216 262 1080 262 930Z', pele)
    s += pa('M250 930 C280 800 400 790 500 770 C600 800 660 860 684 940 C690 780 600 716 466 716 C330 716 240 780 250 930Z', DD)
    for x, m in ((372, 1), (560, -1)):
        s += pa(f'M{x-62} 962 Q{x} 890 {x+62} 962 Q{x} 1016 {x-62} 962Z', OF) + ci(x, 956, 30, TE) + ci(x, 956, 15, DD) + ci(x + 10, 945, 7, OF)
        s += tr(f'M{x-66} 960 Q{x} 884 {x+66} 960', DD, 12)
        s += tr(f'M{x-60*m} {872} Q{x} {820} {x+62*m} {866 if m>0 else 866}', DD, 17)
    s += tr('M456 1010 Q440 1054 470 1062', '#a86a45', 9)
    s += pa('M420 1122 Q466 1090 512 1122 Q500 1172 466 1172 Q432 1172 420 1122Z', TE) + pa('M436 1126 Q466 1112 496 1126 Q466 1140 436 1126Z', OF)
    s += pa('M328 1004 C350 1040 356 1056 356 1072 A24 24 0 0 1 308 1072 C308 1056 312 1040 328 1004Z', OF)
    s += ci(258, 1080, 22, GO) + ci(674, 1080, 22, GO)
    o += g_(t)
    # a fala fica dentro da tela, como legenda de novela
    fala = box(136, 1186, '“Como assim, carência?!”', f'width:660px;height:90px;text-align:center;font:600 42px/82px Poppins;color:{OF};background:{DD}')
    o += box(136, 696, box(0, 0, box(-136, -696, g_(s)), 'width:660px;height:490px;overflow:hidden') + box(-136, -696, fala), 'width:660px;height:578px;border-radius:58px;overflow:hidden')
    # grade de programação
    o += box(0, 1408, 'Capítulo novo no Instagram', f'width:1080px;text-align:center;font:500 44px/1.2 Poppins;color:{OF}')
    o += box(0, 1458, 'segunda, quarta e sexta', f'width:1080px;text-align:center;font:800 68px/1.1 Sora;letter-spacing:-.05em;color:{OF};white-space:nowrap')
    o += box(0, 1556, f'<div style="display:inline-flex;align-items:center;gap:24px;background:{GO};border-radius:70px;padding:22px 52px 22px 42px">{ig(76, TE)}<span style="font:800 78px/1 Sora;letter-spacing:-.045em;color:{TE};position:relative;top:-3px">@kifer.saude</span></div>', 'width:1080px;text-align:center')
    salvar(o, '05-novela')

# ------------------------------------------------------------------ 06 carência não é isso
def a06():
    o = folha(GO)
    o += g_(ci(540, 940, 560, '#e2b768') + ci(540, 940, 400, '#dcae5b'))
    o += box(0, 236, 'Carência', f'width:1080px;text-align:center;font:800 206px/1.04 Sora;letter-spacing:-.04em;color:{TE}')
    o += box(0, 452, 'não é isso aqui.', f'width:1080px;text-align:center;font:300 82px/1.1 Sora;letter-spacing:-.045em;color:{DD}')
    c = ''
    # braços abertos
    c += tr('M540 1080 L300 1080 Q214 1080 214 994 L214 850', RU, 128) + tr('M540 1000 L780 1000 Q866 1000 866 914 L866 770', RU, 128)
    c += tr('M214 990 L214 850', '#c25d35', 26, 'transform="translate(-22 0)"') + tr('M866 910 L866 770', '#c25d35', 26, 'transform="translate(-22 0)"')
    c += rt(400, 622, 280, 760, 140, RU)
    c += tr('M462 1010 L462 1180', '#c25d35', 26) + tr('M618 1010 L618 1180', '#9a3d1c', 20)
    # espinhos
    def esp(x, y): return tr(f'M{x-13} {y-11} L{x} {y+6} L{x+13} {y-11}', GO, 7)
    for x, y in ((540, 1100), (520, 1010), (572, 985), (420, 1090), (655, 1090), (238, 1010), (296, 1096), (232, 900), (786, 1010), (888, 850), (884, 930), (700, 990)): c += esp(x, y)
    # flor
    for a in range(0, 360, 60): c += f'<ellipse cx="452" cy="612" rx="21" ry="36" fill="{OF}" transform="rotate({a} 452 646)"/>'
    c += ci(452, 646, 21, TE)
    # carinha
    c += ci(478, 836, 38, OF) + ci(602, 836, 38, OF) + ci(484, 826, 22, DD) + ci(608, 826, 22, DD) + ci(492, 816, 8, OF) + ci(616, 816, 8, OF)
    c += tr('M440 776 Q470 748 506 766', DD, 11) + tr('M574 766 Q610 748 640 776', DD, 11)
    c += tr('M504 926 Q540 896 576 926', DD, 12)
    c += ci(440, 900, 22, CL) + ci(640, 900, 22, CL)
    # vaso
    c += pa('M96 1300 L984 1300 L900 2000 L180 2000Z', DD) + rt(50, 1212, 980, 152, 34, TE)
    for k in range(7): c += poli([(225 + k * 90, 1770), (270 + k * 90, 1710), (315 + k * 90, 1770), (270 + k * 90, 1830)], '#3f2618')
    o += g_(c)
    o += box(692, 584, f'<div style="background:{OF};border-radius:30px;padding:16px 34px 20px;font:800 44px/1.1 Sora;letter-spacing:-.04em;color:{TE};white-space:nowrap">me abraça?</div><svg width="60" height="40" style="display:block;margin-left:26px;margin-top:-2px"><path d="M0 0 L54 0 L6 38Z" fill="{OF}"/></svg>', 'transform:rotate(4deg)')
    o += box(50, 1212, f'<div class="f" style="justify-content:center;height:152px;gap:24px">{ig(76, GO)}<span style="font:800 78px/1 Sora;letter-spacing:-.045em;color:{OF};position:relative;top:-4px">@kifer.saude</span></div>', 'width:980px')
    o += box(130, 1396, f'No plano de saúde, é o<br><b style="color:{GO}">tempo de espera</b> para<br>usar cada cobertura.', f'width:820px;text-align:center;font:500 52px/1.3 Poppins;color:{OF}')
    salvar(o, '06-cacto')

# ------------------------------------------------------------------ 07 que palavra é essa
def a07():
    o = folha(SD)
    o += g_(gt(tx(0, 0, '?', 1500, '#dfc8ab'), 'translate(760 1330) rotate(12)'))
    o += box(84, 244, 'Que palavra', f'font:300 100px/1.05 Sora;letter-spacing:-.05em;color:{DD};white-space:nowrap')
    o += box(80, 362, 'é essa?', f'font:800 164px/1.05 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    p = ''
    for j, lin in enumerate(('RE_J', '_STE')):
        for i, l in enumerate(lin):
            x, y = 84 + i * 232, 586 + j * 250
            falta = l == '_'
            gira = ((-2, 2, -3, 2), (3, -2, 2, -2))[j][i]
            c = rt(-106, -112, 212, 224, 34, GO if falta else TE)
            if falta: c += rt(-90, -96, 180, 192, 24, 'none', f'stroke="{TE}" stroke-width="7" stroke-dasharray="20 17"') + tx(0, 50, '?', 146, TE)
            else: c += tx(-3, 57, l, 160, OF)
            p += gt(c, f'translate({x+106} {y+112}) rotate({gira})')
    o += g_(p)
    o += box(84, 1102, f'Dica. Ela chega todo ano<br>na mensalidade.', f'font:600 54px/1.28 Poppins;color:{DD};white-space:nowrap')
    # balão de resposta, como a pessoa responde no próprio status
    o += g_(rt(84, 1280, 912, 166, 52, DD) + poli([(180, 1440), (262, 1440), (180, 1506)], DD))
    o += box(84, 1280, 'Responde aqui', f'width:912px;text-align:center;font:800 84px/158px Sora;letter-spacing:-.04em;color:{GO}')
    o += box(300, 1484, 'e entenda no Instagram', f'font:500 42px/1.2 Poppins;color:{TX};white-space:nowrap')
    o += arroba(84, 1562, 100, TE)
    salvar(o, '07-que-palavra')

# ------------------------------------------------------------------ 08 a banca
def a08():
    o = folha(SD)
    o += g_(ci(900, 330, 210, '#efd9b4') + pa('M0 900 Q150 840 260 900 T560 880 T860 900 T1080 870 L1080 1920 L0 1920Z', '#dcc4a6') + rt(0, 1640, 1080, 280, 0, CO) + rt(0, 1640, 1080, 14, 0, '#b67852'))
    o += box(72, 236, 'Saiu post', f'font:300 96px/1 Sora;letter-spacing:-.05em;color:{DD};white-space:nowrap')
    o += box(68, 326, 'fresquinho.', f'font:800 152px/1.04 Sora;letter-spacing:-.045em;color:{TE};white-space:nowrap')
    b = rt(70, 660, 940, 1010, 0, TE)                                    # corpo
    b += rt(70, 1650, 940, 26, 0, DD)
    b += pa('M20 660 L92 536 L988 536 L1060 660Z', DD) + rt(20, 656, 1040, 30, 0, RU)
    b += rt(98, 706, 884, 660, 0, '#5d1d0b')
    b += rt(98, 1352, 884, 14, 0, GO)
    b += rt(40, 1386, 1000, 44, 0, GO)
    o += g_(b)
    o += box(20, 552, 'BANCA DA KIFER', f'width:1040px;text-align:center;font:800 74px/1.25 Sora;letter-spacing:.02em;color:{GO}')
    for k, t in enumerate(('mei-v2', 'acomodacao')):          # duas capas inteiras, para dar para ler
        x, y = 122 + k * 428, 780
        o += foto(x, y + 20, 408, 458, str(RAIZ / f'kifer.saude/2026-12/{t}/01.jpg'), 408)   # corta o "arraste", que não vale no status
        o += g_(rt(x + 184, y - 76, 40, 124, 8, GO))
    o += box(70, 1452, 'toda segunda, quarta e sexta, no Instagram', f'width:940px;text-align:center;font:600 37px/1.2 Poppins;color:{GO};white-space:nowrap')
    o += box(112, 1530, f'<div class="f" style="gap:22px">{ig(76, OF)}<span style="font:800 78px/1 Sora;letter-spacing:-.045em;color:{OF};position:relative;top:-4px">@kifer.saude</span></div>', 'width:940px')
    # vira-lata caramelo, freguês da banca
    pelo, esc = '#d99a5b', '#b87439'
    k = tr('M1010 1770 Q1072 1740 1052 1668', pelo, 24)
    k += pa('M842 1792 C838 1700 850 1620 892 1590 L968 1590 C1020 1640 1044 1720 1036 1792Z', pelo)
    k += pa('M872 1792 C870 1720 876 1670 900 1640 C930 1680 934 1740 930 1792Z', '#edc08a')
    k += rt(836, 1764, 92, 34, 17, pelo) + rt(944, 1764, 100, 34, 17, esc)
    k += pa('M850 1506 C850 1452 890 1430 930 1430 C980 1430 1010 1460 1010 1512 C1010 1574 976 1608 926 1608 C876 1608 850 1570 850 1506Z', pelo)
    k += pa('M864 1450 C826 1444 804 1490 812 1548 C842 1548 872 1510 884 1462Z', esc) + pa('M986 1450 C1024 1444 1046 1490 1038 1548 C1008 1548 980 1510 970 1462Z', esc)
    k += pa('M888 1552 C888 1524 906 1514 928 1514 C952 1514 970 1524 970 1552 C970 1584 952 1600 928 1600 C906 1600 888 1584 888 1552Z', '#edc08a')
    k += rt(910, 1522, 38, 26, 13, DD) + tr('M928 1548 L928 1562 M906 1566 Q928 1586 950 1566', DD, 6) + ci(896, 1500, 11, DD) + ci(962, 1500, 11, DD)
    k += rt(876, 1600, 106, 22, 11, GO)
    o += g_(gt(k, 'translate(4 104)'))
    salvar(o, '08-banca')

# ------------------------------------------------------------------ 09 o @ é um estetoscópio
def a09():
    o = folha(DD)
    o += g_(ci(540, 900, 640, '#35200f'.replace('0f', '15')))
    o += box(84, 244, 'Esse @ escuta', f'font:300 92px/1.05 Sora;letter-spacing:-.05em;color:{OF};white-space:nowrap')
    o += box(80, 336, 'a sua dúvida.', f'font:800 130px/1.08 Sora;letter-spacing:-.045em;color:{GO};white-space:nowrap')
    cx, cy, R, r = 520, 920, 356, 150
    # tubo em forma de @
    d = f'M{cx+r} {cy-r-6} L{cx+r} {cy+70} C{cx+r} {cy+190} {cx+R} {cy+190} {cx+R} {cy} A{R} {R} 0 1 0 {cx+190} {cy+301}'
    e = tr(d, TE, 74) + tr(d, RU, 26)
    # saída em Y para as olivas
    e += tr(f'M{cx+190} {cy+301} C{cx+270} {cy+256} {cx+330} {cy+290} {cx+440} {cy+236}', GO, 24) + tr(f'M{cx+190} {cy+301} C{cx+280} {cy+300} {cx+320} {cy+400} {cx+444} {cy+372}', GO, 24)
    e += ci(cx + 190, cy + 301, 44, GO)
    e += f'<ellipse cx="{cx+462}" cy="{cy+226}" rx="40" ry="30" fill="{OF}" transform="rotate(-26 {cx+462} {cy+226})"/><ellipse cx="{cx+466}" cy="{cy+368}" rx="40" ry="30" fill="{OF}" transform="rotate(-10 {cx+466} {cy+368})"/>'
    # campânula
    e += ci(cx, cy, r + 26, GO) + ci(cx, cy, r - 8, OF) + ci(cx, cy, r - 34, TE)
    o += g_(e)
    o += box(cx - 66, cy - 60, ks(134, GO))
    o += box(0, 1306, 'kifer.saude', f'width:1080px;text-align:center;font:800 164px/1.15 Sora;letter-spacing:-.042em;color:{OF}')
    o += box(0, 1512, f'<div class="f" style="justify-content:center;gap:22px">{ig(56, GO)}<span style="font:500 42px/1 Poppins;color:{SD}">Plano de saúde explicado no Instagram</span></div>', 'width:1080px')
    salvar(o, '09-estetoscopio')

# ------------------------------------------------------------------ 10 Copa rticipação
def a10():
    o = folha(RU)
    f = ''
    for k, (x, y, a) in enumerate(((70, 150, 20), (250, 90, -35), (520, 130, 50), (800, 80, 10), (980, 190, -20), (60, 760, 40), (1010, 700, 15), (110, 1010, -30), (985, 1020, 60), (50, 1270, 10), (1030, 1300, -45), (160, 880, 70), (930, 860, 30), (60, 1700, 25), (1000, 1740, -15), (180, 1800, 50), (880, 1830, 10))):
        f += gt(rt(-26, -11, 52, 22, 5, '#c8602f') if k % 3 else ci(0, 0, 17, '#c8602f'), f'translate({x} {y}) rotate({a})')
    o += g_(f)
    o += box(0, 206, 'Copa', f'width:1080px;text-align:center;font:800 276px/1 Sora;letter-spacing:-.05em;color:{GO}')
    o += box(0, 466, 'rticipação', f'width:1080px;text-align:center;font:800 134px/1.1 Sora;letter-spacing:-.04em;color:{OF}')
    o += box(0, 636, 'não dá taça para ninguém.', f'width:1080px;text-align:center;font:500 52px/1.2 Poppins;color:{OF}')
    t = tr('M300 812 C130 800 130 1030 372 1072', GO, 46) + tr('M780 812 C950 800 950 1030 708 1072', GO, 46)
    t += pa('M270 740 L810 740 C810 1010 730 1140 540 1140 C350 1140 270 1010 270 740Z', GO)
    t += pa('M330 740 L396 740 C396 960 430 1060 480 1112 C380 1070 330 950 330 740Z', '#f1d59c')
    t += rt(236, 716, 608, 54, 27, '#f1d59c')
    t += pa('M496 1130 L584 1130 L600 1250 L480 1250Z', '#d3a75c') + rt(440, 1176, 200, 34, 17, GO)
    t += rt(330, 1236, 420, 60, 18, GO) + rt(110, 1290, 860, 270, 34, DD)
    o += g_(t)
    o += box(270, 814, f'<div style="font:800 66px/1 Sora;letter-spacing:-.045em;color:{TE}">@kifer.saude</div><div class="f" style="justify-content:center;margin-top:34px">{ig(120, TE)}</div>', 'width:540px;text-align:center')
    o += box(110, 1322, f'É o que você paga,<br>além da mensalidade,<br><b style="color:{GO}">quando usa o plano.</b>', f'width:860px;text-align:center;font:500 52px/1.3 Poppins;color:{OF}')
    o += box(0, 1592, 'Te explico no Instagram', f'width:1080px;text-align:center;font:600 46px/1.2 Poppins;color:{OF}')
    salvar(o, '10-copa')

from kit import _url
A_ = {k[1:]: v for k, v in list(globals().items()) if len(k) == 3 and k[0] == 'a' and k[1:].isdigit()}
for k in (sys.argv[1:] or [k for k in A_ if k != '04']): A_[k]()
