"""Três propostas de capa para Consulta de pijama."""
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

PASTA = Path(__file__).resolve().parents[1]
RAIZ = next(p for p in PASTA.parents if (p / "marca").is_dir())
sys.path.insert(0, str(RAIZ / ".claude/skills/artes-instagram/scripts"))
from kit import (W, H, CL, CO, CR, DD, GO, OF, PS, RU, SD, TE, TX,
                 box, ci, fotografar, g_, gt, ic, lock, mao, pa, rt, tr, tx)


def texto(x, y, t, tam, cor, peso=800):
    return tx(x, y, t, tam, cor, peso, "start", "-.04em")


def etiqueta(x, y, fundo, cor, t):
    return box(x, y, ic("video-camera", 38, cor) + t,
               f"background:{fundo};color:{cor};font:700 27px Sora;"
               "letter-spacing:.07em;display:flex;align-items:center;gap:12px;"
               "border-radius:40px;padding:14px 23px;white-space:nowrap")


def entrada():
    # A porta de casa vira a entrada do consultório. A faixa de luz sai à direita.
    desenho = rt(0, 0, W, H, 0, PS)
    desenho += pa("M0 1135H1080V1350H0Z", CO)
    desenho += pa("M79 1350L485 1050H1010L1080 1170V1350Z", GO)
    desenho += rt(183, 208, 785, 944, 22, SD)
    desenho += rt(210, 229, 737, 924, 11, DD)
    desenho += rt(868, 247, 67, 905, 0, GO)
    desenho += pa("M241 249L881 356V1062L241 1250Z", RU)
    desenho += pa("M241 249L217 253V1240L241 1250Z", TE)
    desenho += tr("M282 334L831 411V1008L282 1149Z", CL, 6)
    desenho += tr("M297 925L811 829M297 946L811 846", TE, 4)
    placa = rt(0, 0, 441, 102, 10, GO)
    placa += ci(22, 50, 5, TE) + ci(419, 50, 5, TE)
    placa += rt(43, 33, 44, 33, 6, TE) + pa("M84 43L106 33V66L84 56Z", TE)
    placa += texto(126, 61, "CONSULTA POR VÍDEO", 24, DD, 700)
    desenho += gt(placa, "translate(330 391) skewY(8)")
    escrito = texto(0, 0, "A consulta", 94, OF, 300)
    escrito += texto(-1, 113, "bateu", 139, OF)
    escrito += texto(0, 226, "à porta", 110, GO)
    desenho += gt(escrito, "translate(320 595) skewY(5)")
    desenho += ci(786, 925, 42, TE)+ci(786, 919, 30, GO)+ci(778, 911, 8, OF)
    desenho += rt(813, 921, 47, 12, 6, GO)
    desenho += tr("M984 1189Q1016 1163 948 1123M948 1123L980 1123M948 1123L958 1154", DD, 5)
    return g_(desenho) + lock(88, 80, TE, TE, 54) + mao("pode entrar", 732, 1213, 35, DD, -7)


def camera():
    # A lente vira o campo de visão de uma teleconsulta.
    s = rt(0, 0, W, H, 0, DD)
    s += pa("M353 450L1080 214V1140L359 1097Z", TX)
    for y in (461, 552, 669, 816, 991, 1169):
        s += tr(f"M1080 {y}L385 761", TE, 4)
    for r, c, x in [(402, RU, 749), (394, GO, 749), (372, TE, 733),
                    (331, CL, 733), (312, DD, 722), (285, TX, 711),
                    (218, TE, 711), (173, DD, 711)]:
        s += ci(x, 915, r, c)
    for i in range(12):
        s += gt(rt(-3, -364, 6, 20, 2, GO), f"translate(733 915) rotate({i*30})")
    s += '<clipPath id="vidro"><circle cx="711" cy="915" r="172"/></clipPath>'
    s += '<g clip-path="url(#vidro)">'
    s += ci(739, 864, 120, CO)
    s += pa("M533 1071Q563 985 648 971L709 958L783 979Q867 1001 893 1071Z", OF)
    s += pa("M664 951L660 991L711 1030L758 992L746 947Z", CO)
    s += pa("M647 832Q692 788 757 824L771 902Q758 962 711 975Q663 963 644 911Z", PS)
    s += pa("M644 902Q616 875 632 830Q640 776 704 776Q783 768 786 853L769 897L748 845Q702 838 675 861Z", DD)
    s += tr("M660 884H699V900Q696 910 681 910Q664 909 662 899ZM718 884H757L754 899Q752 910 736 910Q722 909 719 900ZM700 889Q708 883 717 889", DD, 6)
    s += ci(680, 896, 4, DD) + ci(737, 896, 4, DD)
    s += tr("M701 936Q713 944 727 934M660 990Q663 1054 694 1065", TE, 5)
    s += rt(746, 1015, 51, 21, 4, CO)
    s += '</g>'
    for cx, cy, f in [(580, 785, 1), (841, 785, -1), (580, 1044, 1), (841, 1044, -1)]:
        dy = 32 if cy < 900 else -32
        s += tr(f"M{cx} {cy+dy}V{cy}H{cx+32*f}", GO, 6)
    s += tr("M85 870H294M85 902H261", CO, 3)
    s += texto(80, 318, "A câmera", 144, OF, 300)
    s += texto(80, 475, "vê tudo?", 170, GO)
    s += texto(84, 966, "O que fica", 36, OF, 600)
    s += texto(84, 1014, "fora do quadro", 36, OF, 600)
    s += tr("M89 1064H215m-21-17 22 17-22 17", GO, 5)
    return g_(s) + etiqueta(84, 88, TE, OF, "CONSULTA POR VÍDEO") + lock(82, 1210, GO, OF, 54)


def pantufa(cor, interior):
    desenho = pa("M-92 123C-133 99-111 45-88-17C-69-76-54-151 17-159"
                 "C95-168 131-112 121-40C116 10 81 55 54 95C17 148-45 157-92 123Z", cor)
    desenho += pa("M-62 84C-85 68-66 12-42-16C-15-52 37-53 49-20"
                  "C62 13 23 86-17 105Q-43 115-62 84Z", interior)
    desenho += tr("M-89 -39Q6 7 119 -49M-80 -63Q17 -26 122 -77", TE, 6)
    desenho += tr("M-44 -121Q5 -169 64 -135", PS, 9)
    return desenho


def bilhete():
    s = rt(0, 0, W, H, 0, GO)
    s += tr("M-133 1315Q95 1104 246 1197T608 1265Q881 1190 1156 1227", CO, 5, 'stroke-dasharray="14 20"')
    s += ci(1104, 325, 490, SD, 'opacity=".40"')
    ticket = rt(0, 0, 1250, 696, 34, OF)
    ticket += pa("M0 0H1250V109H0Z", TE)
    ticket += rt(757, 109, 493, 587, 0, CR)
    ticket += tr("M757 119V687", CO, 3, 'stroke-dasharray="10 15"')
    ticket += ci(757, 0, 23, GO) + ci(757, 696, 23, GO)
    ticket += texto(69, 66, "BILHETE DA TELECONSULTA", 32, OF, 700)
    ticket += texto(66, 246, "Da sala para", 101, TE, 300)
    ticket += texto(65, 373, "a consulta", 124, DD)
    ticket += tr("M70 441H689", SD, 4)
    ticket += texto(71, 515, "ORIGEM", 28, TE, 700)
    ticket += texto(70, 579, "Sua casa", 49, DD)
    ticket += texto(386, 515, "DESTINO", 28, TE, 700)
    ticket += texto(385, 579, "Consulta por vídeo", 39, DD)
    ticket += tr("M284 562h65m-18-16 19 16-19 17", TE, 4)
    for i, largura in enumerate([8, 4, 12, 3, 6, 4, 10, 9, 4, 12, 6, 4, 9, 7, 5, 8, 10]):
        ticket += rt(814+i*15, 591, largura, 45, 0, DD)
    ticket += gt(pantufa(RU, PS), "translate(886 340) rotate(8) scale(.8)")
    ticket += gt(pantufa(TE, PS), "translate(1027 366) rotate(22) scale(.84)")
    s += gt(ticket, "translate(6 426) rotate(-10)")
    s += tr("M678 1054Q752 1029 801 977M801 977L794 1016M801 977L762 987", TE, 5)
    return g_(s) + lock(90, 86, TE, TE, 54) + mao("pode ir de pantufa", 428, 1105, 38, TE, -10)


def salvar():
    capas = [entrada(), camera(), bilhete()]
    html = "".join(box(i*W, 0, capa, f"width:{W}px;height:{H}px;overflow:hidden")
                   for i, capa in enumerate(capas))
    faixa = fotografar(html, 3*W, H)
    previa = Image.new("RGB", (1512, 690), OF)
    letra_fonte = ImageFont.truetype(str(RAIZ/"marca/fontes/Sora-700.ttf"), 37)
    for i, letra in enumerate("ABC"):
        x = 18 + i*498
        imagem = faixa.crop((i*W, 0, (i+1)*W, H)).resize((720, 900), Image.Resampling.LANCZOS)
        imagem.save(PASTA/f"capa-{letra.lower()}.jpg", quality=89, subsampling=0)
        previa.paste(imagem.resize((480, 600), Image.Resampling.LANCZOS), (x, 18))
        ImageDraw.Draw(previa).text((x+240, 651), letra, TE, font=letra_fonte, anchor="mm")
    previa.save(PASTA/"tres-capas.jpg", quality=92, subsampling=0)


if __name__ == "__main__":
    salvar()
