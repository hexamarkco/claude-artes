"""Três estudos vetoriais independentes para a capa do @kifer.saude."""
import pathlib
import sys
from math import cos, sin, radians
from PIL import Image, ImageDraw, ImageFont

pasta = pathlib.Path(__file__).resolve().parents[1]
raiz = next(p for p in pasta.parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import (W, H, TE, RU, CL, GO, PS, CO, SD, CR, OF, DD, TX,
                 box, ci, rt, pa, tr, tx, gt, lock, ic, fotografar)


def el(x, y, a, b, cor, ang=0):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{cor}" '
            f'transform="rotate({ang} {x} {y})"/>')


def linha(x, y, texto, tam, cor, peso=800, alin="middle", ls="-.035em"):
    return tx(x, y, texto, tam, cor, peso, alin, ls)


def rotulo(x, y, fundo, cor, texto="EXAME DE SANGUE"):
    return box(x, y, ic("drop", 37, cor) + texto,
               f'background:{fundo};color:{cor};font:700 28px Sora;'
               'letter-spacing:.08em;display:flex;align-items:center;'
               'gap:12px;border-radius:50px;padding:13px 26px;white-space:nowrap')


def tela(fundo, conteudo):
    return f'<svg width="{W}" height="{H}" style="background:{fundo}">{conteudo}</svg>'


def cafe():
    # Pano de mesa, pires e asa da xícara vistos de cima.
    s = rt(0, 0, 1080, 1350, 0, TE)
    pano = rt(-300, 0, 1900, 1000, 0, RU)
    for i in range(-2, 12):
        pano += rt(i*135, 0, 60, 1000, 0, CL, 'opacity=".38"')
        pano += rt(-300, i*135, 1900, 60, 0, CL, 'opacity=".38"')
    s += gt(pano, "translate(0 1360) rotate(-27)")
    x, y = 490, 708
    for r, cor in [(594, SD), (581, OF), (554, CO), (546, OF), (535, CO),
                   (530, OF), (498, CR)]:
        s += ci(x, y, r, cor)
    asa = "M875 610 C996 610 1070 536 1070 708 S996 806 875 806"
    s += tr(asa, SD, 115) + tr(asa, OF, 96)
    for r, cor in [(485, SD), (478, OF), (445, SD), (433, CO), (425, TX)]:
        s += ci(x, y, r, cor)
    # A espuma acompanha o sentido do giro do café.
    s += pa("M88 583 A421 421 0 0 1 882 556 Q842 479 794 466 "
            "C654 462 668 338 515 360 S165 345 88 583Z", CO)
    s += ci(x, y+8, 398, DD)
    s += pa("M117 567 C189 319 529 231 746 406 C510 280 276 356 117 567", CO)
    s += pa("M97 719 C117 939 328 1086 504 1049 Q623 1021 731 993 "
            "A398 398 0 0 1 97 719", TX)
    s += tr("M308 1025 Q405 1079 524 1069 M556 1062 Q581 1059 613 1048", CO, 6)
    for a, radius, size in [(204,395,9),(208,385,5),(218,392,11),(221,393,4),
                            (228,396,17),(232,385,5),(234,408,6),(238,393,8),
                            (241,382,4),(256,404,6),(277,388,6),(296,395,20),
                            (291,381,5),(302,405,7),(305,384,9),(318,395,4),
                            (29,393,6),(34,394,11),(38,384,4),(41,400,9),
                            (55,386,8),(58,395,4),(117,399,9),(121,390,5)]:
        bx, by = x + radius*cos(radians(a)), y + radius*sin(radians(a))
        s += ci(bx, by, size, GO if size < 10 else CO)
        if size > 9:
            s += ci(bx, by, size*.71, TX) + ci(bx-3, by-4, size*.17, OF)
    s += linha(x, 566, "Só um gole", 108, OF, 300)
    s += linha(x, 731, "quebra", 160, GO)
    s += linha(x, 885, "o jejum?", 146, GO)
    # Pequena colher no pano.
    colher = pa("M-16 80 Q-7 231 -32 497 C-46 577 46 577 32 497 Q7 231 16 80Z", SD)
    colher += el(0, 0, 66, 105, CR) + el(0, -2, 53, 91, SD)
    colher += pa("M-36 34 Q-63 -51 14 -88 Q-32 -47 -36 34", OF)
    s += gt(colher, "translate(991 1070) rotate(43)")
    return (tela(TE, s) + rotulo(77, 37, DD, OF)
            + lock(748, 46, GO, OF, 54))


def relogio():
    # Despertador com talheres no lugar dos ponteiros.
    s = ci(1170, 1120, 1020, SD, 'opacity=".34"')
    s += ci(-145, 1026, 484, SD, 'opacity=".42"')
    corpo = tr("M0 -567 V-680", DD, 34) + rt(-65, -717, 130, 56, 19, TE)
    for lado in [-1, 1]:
        sino = tr("M0 -690V-525", DD, 40)
        sino += rt(-39, -796, 78, 91, 32, DD)
        sino += pa("M-208 -598 A208 171 0 0 1 208 -598Z", RU)
        sino += pa("M-200 -610 Q-173 -725 -65 -751 Q-114 -706 -122 -610Z", CL)
        sino += rt(-223, -619, 446, 44, 20, TE)
        corpo += gt(sino, f"rotate({lado*43})")
    for r, c in [(621, TE), (592, RU), (565, DD), (543, GO)]:
        corpo += ci(0, 0, r, c)
    for i in range(60):
        marca = rt(-5, -519, 10, 32, 5, RU)
        if not i % 5:
            marca = rt(-10, -521, 20, 42, 10, TE)
        corpo += gt(marca, f"rotate({6*i})")
    for i in [9,10,11,12,1,2,3]:
        a = radians(i*30)
        corpo += linha(round(400*sin(a)), round(-400*cos(a))+32, str(i), 89, TE)
    garfo = pa("M-18 37 Q-12 -61 -15 -138 C-17 -180 -55 -165 -55 -205 "
               "L-49 -312 Q-45 -325 -40 -312 L-35 -225 Q-30 -212 -25 -225 "
               "L-22 -312 Q-17 -326 -12 -312 L-6 -225 Q0 -212 6 -225 "
               "L12 -312 Q17 -326 22 -312 L25 -225 Q30 -212 35 -225 L40 -312 "
               "Q45 -325 49 -312 L55 -205 C55 -165 17 -180 15 -138 L18 37Z", DD)
    faca = pa("M-24 32 L-17 -146 L-48 -156 Q-52 -291 9 -337 Q23 -349 23 -322 "
              "L19 -133 L26 32Z", DD)
    corpo += gt(garfo, "rotate(-57) scale(.93)") + gt(faca, "rotate(49) scale(.94)")
    corpo += tr("M-21 80 L63 -262", RU, 10)
    corpo += ci(0, 0, 49, DD) + ci(0, 0, 30, OF) + ci(0, 0, 16, RU)
    s += gt(corpo, "translate(560 1202) rotate(7) scale(.90)")
    s += tr("M102 616 l-34 -32 M169 574 l-17 -43 M996 647 l37 -42", CL, 16)
    s += linha(82, 283, "Quantas horas", 127, DD, 400, "start")
    s += linha(77, 459, "de jejum?", 191, TE, 800, "start")
    return tela(CR, s) + rotulo(85, 71, TE, OF) + lock(735, 81, TE, TE, 54)

def mordida():
    s = ci(940, 940, 895, CL, 'opacity=".24"')
    # Coque, cachos e faixa de cabelo.
    for x, y, r in [(1093,414,245),(1007,171,134),(1110,311,157),
                    (353,957,294),(269,1205,239),(910,1067,597),(542,888,287)]:
        s += ci(x, y, r, DD)
    s += tr("M947 302 C906 133 1096 120 1070 233 Q1046 298 965 264 "
            "M1024 101 Q898 67 906 208 M223 775 Q104 813 128 923", TX, 17)
    s += pa("M696 577 Q803 400 1066 384 L1123 540 Q860 466 696 577", TE)
    s += pa("M786 487 Q903 395 1093 439 L1093 463 Q919 414 786 487", CL)
    # Rosto em close. As pupilas acompanham o biscoito.
    s += el(296, 1118, 71, 113, DD, -30)
    s += pa("M219 948 L372 932 L341 1113 L253 1127Z", DD)
    s += el(768, 1153, 427, 566, CO, 9)
    s += pa("M306 1055 Q375 1079 389 889 Q668 875 831 661 "
            "Q852 819 1117 887 L1206 551 L753 532 L377 682Z", DD)
    s += tr("M391 809 Q560 805 689 650 M498 813 Q618 771 688 684 "
            "M878 609 Q924 723 1038 763", TX, 15)
    s += tr("M464 955 Q513 895 576 918 M786 847 Q876 786 950 854", DD, 30)
    for x, y, ang in [(550,1080,11), (862,1020,-9)]:
        olho = el(0, 0, 103, 119, OF)
        olho += ci(-37, 39, 52, DD) + ci(-52, 20, 12, OF)
        olho += tr("M-101 -25 C-86 -148 75 -149 101 -25", DD, 15)
        olho += tr("M61 -100 l13 -31 M85 -77 l26 -27", DD, 11)
        s += gt(olho, f"translate({x} {y}) rotate({ang})")
    s += pa("M703 1059 L647 1194 Q674 1225 733 1185Z", RU)
    s += el(754, 1285, 56, 60, TE, -15) + el(751, 1293, 39, 46, DD, -15)
    s += el(970, 1190, 78, 48, CL, -16)
    for x, y in [(911,1188),(953,1162),(969,1204),(1013,1173),(1024,1146)]:
        s += ci(x, y, 6, TE)
    # A mordida interrompe a curva. Migalhas no caminho do olhar.
    biscoito = pa("M167 940 Q135 1001 216 1019 Q188 1087 261 1102 "
                  "Q252 1160 346 1162 A278 278 0 1 1 167 940Z", RU)
    biscoito += pa("M167 940 Q135 1001 216 1019 Q188 1087 261 1102 "
                   "Q252 1160 346 1162 A257 257 0 1 1 167 940Z", GO)
    for x, y, r in [(112,1016,18),(36,1130,20),(156,1148,32),
                    (274,1218,18),(88,1283,27),(214,1335,24)]:
        biscoito += gt(pa("M-22 -15 Q-10 -35 18 -21 Q35 -9 19 16 "
                          "Q9 34 -12 25 Q-33 12 -22 -15Z", TX),
                       f"translate({x} {y}) rotate({x}) scale({r/24})")
    for x, y, r in [(53,1004,8),(124,1085,12),(155,1071,6),(243,1266,8),
                    (287,1291,6),(140,1303,8),(67,1205,11),(183,1228,6)]:
        biscoito += el(x, y, r*1.35, r, CO, -26)
    s += gt(biscoito, "translate(-25 0)")
    for x, y, r in [(267,898,20),(314,926,9),(330,994,16),(378,1029,9)]:
        s += rt(x, y, r*1.4, r, 4, GO, f'transform="rotate(28 {x} {y})"')
    s += tr("M94 887 l-51 -14 M127 839 l-38 -46 M183 813 l-2 -58", OF, 14)
    s += linha(78, 320, "Comi.", 203, DD, 800, "start")
    s += linha(84, 470, "E agora?", 158, TE, 400, "start")
    return (tela(GO, s) + rotulo(85, 68, DD, OF, "JEJUM PARA EXAME DE SANGUE")
            + lock(93, 548, TE, TE, 54))


if __name__ == "__main__":
    artes = [cafe(), relogio(), mordida()]
    pagina = "".join(box(i*W, 0, html, f"width:{W}px;height:{H}px;overflow:hidden")
                     for i, html in enumerate(artes))
    faixa = fotografar(pagina, 3*W, H)
    quadro = Image.new("RGB", (1512, 696), OF)
    fonte = ImageFont.truetype(str(raiz/"marca/fontes/Sora-700.ttf"), 35)
    for i, letra in enumerate("ABC"):
        capa = faixa.crop((i*W, 0, (i+1)*W, H))
        capa.save(pasta / f"capa-{letra.lower()}.jpg", quality=90, subsampling=0)
        x = 18 + i*498
        quadro.paste(capa.resize((480, 600), Image.Resampling.LANCZOS), (x, 18))
        ImageDraw.Draw(quadro).text((x+240, 656), letra, TE, font=fonte, anchor="mm")
    quadro.save(pasta / "tres-capas.jpg", quality=92, subsampling=0)
