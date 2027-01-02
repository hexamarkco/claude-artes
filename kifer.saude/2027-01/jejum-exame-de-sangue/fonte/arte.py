"""Carrossel do jejum. Desenhos originais da proposta B e detalhes dos estudos A e C."""
import pathlib
import sys
from math import cos, sin, radians
from PIL import Image

raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import (W, H, A, TE, RU, CL, GO, PS, CO, SD, CR, OF, DD, TX, X,
                 box, ci, rt, pa, tr, tx, gt, lock, ic, pg, olho, chao,
                 tit, p, zp, render, g_, clip, icg)

N = 6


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



def talheres(cor):
    garfo = pa("M-18 37 Q-12 -61 -15 -138 C-17 -180 -55 -165 -55 -205 "
               "L-49 -312 Q-45 -325 -40 -312 L-35 -225 Q-30 -212 -25 -225 "
               "L-22 -312 Q-17 -326 -12 -312 L-6 -225 Q0 -212 6 -225 "
               "L12 -312 Q17 -326 22 -312 L25 -225 Q30 -212 35 -225 L40 -312 "
               "Q45 -325 49 -312 L55 -205 C55 -165 17 -180 15 -138 L18 37Z", cor)
    faca = pa("M-24 32 L-17 -146 L-48 -156 Q-52 -291 9 -337 Q23 -349 23 -322 "
              "L19 -133 L26 32Z", cor)
    return garfo, faca


def relogio():
    # Despertador com talheres no lugar dos ponteiros.
    s = ci(1170, 1120, 1020, SD, 'opacity=".34"')
    s += ci(-145, 1026, 484, SD, 'opacity=".42"')
    fundo = s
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
    garfo, faca = talheres(DD)
    corpo += gt(garfo, "rotate(-57) scale(.93)") + gt(faca, "rotate(49) scale(.94)")
    corpo += tr("M-21 80 L63 -262", RU, 10)
    corpo += ci(0, 0, 49, DD) + ci(0, 0, 30, OF) + ci(0, 0, 16, RU)
    s = gt(corpo, "translate(560 1202) rotate(7) scale(.90)")
    s += tr("M102 616 l-34 -32 M169 574 l-17 -43 M996 647 l37 -42", CL, 16)
    s += linha(82, 283, "Quantas horas", 127, DD, 400, "start")
    s += linha(77, 459, "de jejum?", 191, TE, 800, "start")
    return (clip(1, g_(fundo)) + clip(2, g_(fundo.replace('opacity=".34"', 'opacity=".075"')))
            + g_(s) + rotulo(85, 71, TE, OF) + lock(735, 81, TE, TE, 54))


def xicara():
    s = ""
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
    return gt(s, "translate(-490 -708)")


def personagem():
    s = ""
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
    return s


def local(i, svg):
    return g_(gt(svg, f"translate({X(i)} 0)"))


def titulo(i, y, texto, cor, tam=104, x=A):
    return box(X(i)+x, y, tit(texto, cor, tam, 800, 1.03, "-.042em"),
               "white-space:nowrap")


def apoio(i, x, y, texto, cor, tam=40):
    return box(X(i)+x, y, p(texto, cor, 0, tam, 1.38), "white-space:nowrap")


def tubo(y, exame, preparo, cor):
    # O rótulo impresso acompanha o frasco. A tampa atravessa a emenda.
    f = rt(0, 0, 959, 226, 113, SD)
    f += rt(15, 14, 932, 198, 99, PS)
    f += rt(30, 30, 895, 166, 83, TE)
    f += tr("M56 93 Q64 63 99 56", CL, 13)
    f += rt(150, 0, 696, 226, 0, OF)
    f += linha(187, 84, exame, 47, TX, 400, "start", "-.02em")
    f += linha(185, 165, preparo, 51 if len(preparo) > 13 else 68, TE, 800, "start")
    for j, largura in enumerate([9,4,8,3,6,12,4,7]):
        f += rt(747+j*11, 34, largura, 158, 0, DD)
    f += rt(847, 7, 94, 212, 12, CO)
    f += rt(908, -22, 130, 270, 22, cor)
    for j in range(7):
        f += rt(920+j*16, 0, 8, 226, 4, DD, 'opacity=".16"')
    return gt(f, f"translate(90 {y})")


def horas():
    # O arco destacado vai das 23h até as 7h, oito intervalos iguais.
    s = ci(0, 0, 405, TX) + ci(0, 0, 373, DD)
    s += tr("M-183 -316.97 A366 366 0 1 1 -183 316.97", GO, 53)
    for i in range(60):
        tamanho = 42 if i % 5 == 0 else 13
        cor = TE if i <= 35 or i >= 55 else CO
        s += gt(rt(-4, -386, 8, tamanho, 4, cor), f"rotate({i*6})")
    garfo, faca = talheres(OF)
    s += gt(garfo, "rotate(-30) scale(.93)")
    s += gt(faca, "rotate(-150) scale(.9)")
    s += ci(0, 0, 42, RU)+ci(0, 0, 20, GO)
    s += linha(154, 44, "8h", 141, OF)
    for a in [-30, -150]:
        s += gt(ci(0, -366, 32, GO) + ci(0, -366, 17, TE), f"rotate({a})")
    s = gt(s, "translate(633 840)")
    s += linha(92, 527, "23h", 94, GO, 800, "start")
    s += linha(94, 584, "Fim do jantar", 34, OF, 400, "start")
    s += linha(111, 1181, "7h", 100, GO, 800, "start")
    s += linha(115, 1243, "Hora da coleta", 36, OF, 400, "start")
    s += icg("moon", 141, 402, 79, GO)
    s += icg("sun", 173, 1044, 84, GO)
    return s


def copo():
    # Vidro e ondulação da água em cores chapadas.
    s = pa("M0 0 H422 L373 492 Q370 530 211 530 Q52 530 49 492Z", OF)
    s += el(211, 0, 211, 46, OF) + el(211, 0, 190, 31, PS)
    s += pa("M18 5 L404 5 L354 477 Q211 524 68 477Z", PS)
    s += pa("M29 134 Q211 65 393 134 L355 474 Q211 521 67 474Z", SD)
    s += el(211, 134, 182, 30, CR)
    s += tr("M69 64 L103 425 M337 169 L313 386", OF, 15)
    for x, y, r in [(150, 267, 14), (164, 224, 6), (244, 353, 10), (230, 395, 6)]:
        s += ci(x, y, r, "none", f'stroke="{OF}" stroke-width="5"')
    s += pa("M193 -300 H253 L251 91 Q264 124 300 132 Q229 149 158 133 Q197 112 193 80Z", CR)
    s += tr("M213 -240 V93", OF, 10)
    s += pa("M137 39 Q72 -45 129 -25 Q152 -17 137 39 M298 77 Q300 8 329 29 Q351 45 298 77", OF)
    return gt(s, "translate(591 172) rotate(5) scale(.83)")


def montar():
    # O desenho da capa continua na margem da segunda lâmina.
    o = "".join(chao(i, cor) for i, cor in enumerate([CR, TE, DD, GO, PS, TE], 1))
    o += clip(1, relogio(), 2)
    o += clip(2, local(2, ci(1023, 497, 602, RU, 'opacity=".26"')))
    o += olho(X(2)+A, 98, "PREPARO PARA ADULTOS", GO) + pg(2, N, GO)
    o += titulo(2, 181, "Depende<br>do exame.", OF, 124)
    o += local(2, tubo(532, "Só hemograma", "Em geral, sem jejum", GO)
               + tubo(844, "Glicemia de jejum", "8 a 12 horas", CL))
    o += apoio(2, 115, 1140, "Mostre o pedido completo ao laboratório<br>e confirme o preparo.", OF, 39)

    # A duração informada pelo laboratório determina a hora de parar.
    o += olho(X(3)+A, 98, "UM EXEMPLO", GO) + pg(3, N, GO)
    o += titulo(3, 174, "Como contar 8 horas?", OF, 80)
    o += apoio(3, A, 302, "Conte do fim da última refeição até a coleta.", PS, 37)
    o += local(3, horas())

    # Mesa do café. O pano atravessa as lâminas 4 e 5.
    pano = rt(0, 0, 1860, 1000, 0, TE)
    for i in range(17):
        pano += rt(i*114, 0, 52, 1000, 0, RU, 'opacity=".52"')
        pano += rt(0, i*114, 1860, 52, 0, RU, 'opacity=".52"')
    o += clip(4, local(4, gt(pano, "translate(-100 760) rotate(-6)")), 2)
    o += local(4, copo())
    o += olho(X(4)+A, 98, "DURANTE O JEJUM", TE) + pg(4, N, DD)
    o += titulo(4, 207, "E a água?", DD, 106)
    o += apoio(4, A, 391, "Em geral, pode<br>beber água pura.", DD, 41)
    o += local(4, gt(xicara(), "translate(273 1133) rotate(-45) scale(.43)"))
    o += titulo(4, 789, "E o café?", OF, 93, 574)
    o += apoio(4, 578, 930, "Mesmo sem açúcar,<br>deixe o café para<br>depois da coleta.", OF, 39)

    # A pergunta aparece em um balão, acima da personagem.
    o += clip(5, local(5, ci(1100, 798, 620, CO, 'opacity=".18"')))
    o += olho(X(5)+A, 98, "ANTES DA COLETA", TE) + pg(5, N, TE)
    o += local(5, rt(84, 204, 906, 307, 100, OF)
               + pa("M655 500 Q724 574 806 582 Q760 545 773 498Z", OF))
    o += titulo(5, 262, "Comi sem querer.<br>E agora?", TE, 87, 143)
    o += clip(5, local(5, gt(personagem(), "translate(398 461) scale(.66)")))
    o += titulo(5, 682, "Avise a equipe<br>antes da coleta.", OF, 60)
    o += apoio(5, A, 846, "Ela vai dizer se<br>é preciso remarcar.", OF, 38)

    # Fechamento padrão do perfil.
    g = X(6)
    o += clip(6, local(6, icg("heart", 889, 312, 802, OF, 15, "fill")).replace(
        'overflow:visible;', 'overflow:visible;opacity:.075;'))
    o += pg(6, N, GO)
    o += box(g+A, 243, tit("Salve para rever<br>na véspera do<br>seu exame.", OF, 95, 800, 1.035, "-.05em")
             + p("Confirme com o laboratório se precisa<br>fazer jejum e por quantas horas.", SD, 42, 40, 1.45)
             + zp(mt=51, t="Dúvida sobre a cobertura?", s="Chama a Kifer, link na bio."),
             "width:896px;white-space:nowrap")
    o += lock(g+A, 1218, GO, OF)
    return o


if __name__ == "__main__":
    destino = render(__file__, montar(), N)
    faixa = Image.new("RGB", (W*N, H))
    for i in range(1, N+1):
        with Image.open(destino / f"{i:02}.jpg") as slide:
            faixa.paste(slide, (X(i), 0))
    faixa.resize((2160, 450), Image.Resampling.LANCZOS).save(
        destino / "fonte" / "previa.jpg", quality=94, subsampling=0)
