"""Gera as três propostas de capa e a folha de comparação."""

from pathlib import Path
import sys

from PIL import Image, ImageDraw

RAIZ = next(pasta for pasta in Path(__file__).resolve().parents if (pasta / 'marca').is_dir())
sys.path.insert(0, str(RAIZ / '.claude/skills/artes-instagram/scripts'))

from faixa_pillow import CR, DD, GO, OF, PS, RU, SD, TE, Faixa, fonte


def arraste(faixa, x, y, cor, chamada='Arraste'):
    faixa.texto(x, y, chamada, 32, cor, 500, 'poppins')
    ponta = x + faixa.largura(chamada, 32, 500, 'poppins') + 62
    faixa.traco([(ponta - 34, y + 17), (ponta, y + 17)], cor, 3)
    faixa.traco([(ponta - 10, y + 7), (ponta, y + 17), (ponta - 10, y + 27)], cor, 3)


def fachada(f=None):
    if f is None:
        f = Faixa(1, [PS])
    f.circulo(795, 785, 372, SD)
    f.ret(0, 1228, 1147, 122, CR)
    f.ret(191, 687, 964, 543, TE)
    f.ret(225, 743, 155, 375, CR, 3)
    f.ret(243, 762, 119, 335, DD, 2)
    f.poligono([(243, 864), (362, 831), (362, 861), (243, 894)], TX_CLARO)
    f.ret(423, 743, 672, 484, DD, 2)
    f.ret(698, 746, 398, 479, TX_CLARO, 2)
    f.ret(678, 1055, 419, 134, RU)
    f.ret(655, 1040, 442, 20, SD)
    f.ret(709, 866, 229, 11, CO_CLARO)
    for x, altura in [(724, 42), (766, 58), (810, 35), (854, 49)]:
        f.ret(x, 865 - altura, 32, altura, PS if x in (724, 810) else GO, 5)
    f.ret(819, 980, 65, 60, GO, 6)
    f.ret(894, 958, 80, 82, PS, 7)
    f.traco([(916, 960), (916, 947), (952, 947), (952, 960)], PS, 6)
    f.ret(173, 1196, 954, 34, DD)
    f.poligono([(466, 1200), (627, 1200), (701, 1229), (432, 1229)], GO)

    # A antiga largura da porta, marcada dentro da abertura que cresceu.
    for y in range(791, 1127, 38):
        f.ret(540, y, 4, 18, CO_CLARO, 2)
    f.traco([(474, 984), (611, 984)], GO, 5)
    f.traco([(589, 963), (611, 984), (589, 1005)], GO, 5)
    f.traco([(497, 963), (474, 984), (497, 1005)], GO, 5)

    # O toldo atravessa a borda e conduz o olhar para a próxima lâmina.
    for i in range(8):
        topo = 211 + i * 115
        base = 150 + i * 127
        cor = CR if i % 2 == 0 else RU
        f.poligono([(topo, 622), (topo + 115, 622), (base + 127, 732), (base, 732)], cor)
        f.ret(base, 720, 128, 49, cor, 16)
    f.ret(587, 541, 373, 82, TE, 5)
    f.texto(773, 560, 'MEI EM 2027', 39, OF, 700, ls=.10, al='c')

    f.assinatura(84, 82, TE, DD)
    f.texto(82, 196, 'Seu MEI', 111, DD, 300, ls=-.046)
    f.texto(79, 295, 'ganhou espaço', 114, TE, ls=-.05)
    f.texto(85, 440, 'E seu plano de saúde?', 46, DD, 400, 'poppins')
    arraste(f, 84, 1270, TE, 'Veja o que mudou')
    return f.im


def faturamento():
    f = Faixa(1, [TE])
    f.assinatura(84, 82, GO, OF)
    f.texto(993, 99, 'FATURAMENTO', 29, GO, 700, ls=.12, al='r')
    f.texto(80, 200, 'Teto anual', 113, OF, 300, ls=-.049)
    f.texto(76, 294, 'do MEI', 158, OF, ls=-.055)

    inicio = 84
    largura_nova = 912
    largura_antiga = round(largura_nova * 81 / 110)
    for deslocamento in range(0, largura_nova + 1, 114):
        x = inicio + deslocamento
        f.traco([(x, 508), (x, 1088)], RU, 2)
    f.texto(inicio + 31, 509, '2026', 35, OF, 600, ls=.06)
    f.ret(inicio, 568, largura_antiga, 153, PS, 6)
    f.texto(inicio + 26, 586, 'R$ 81 mil', 121, TE, ls=-.024)

    f.texto(inicio + 31, 770, 'PREVISTO PARA 2027', 35, GO, 700, ls=.07)
    f.ret(inicio, 825, largura_nova, 207, GO, 6)
    f.texto(inicio + 29, 846, 'R$ 110 mil', 158, DD, ls=-.024)
    ponta = inicio + largura_nova
    f.traco([(ponta, 1033), (1088, 1033)], GO, 3)

    f.texto(84, 1137, 'E seu plano de saúde?', 48, OF, 400, 'poppins')
    arraste(f, 84, 1224, GO, 'Veja o que muda')
    return f.im


def cracha(cor, tinta, luz, cabelo, esquerda):
    f = Faixa(1, [DD])
    f.ret(2, 2, 341, 448, cor, 33)
    f.ret(131, 25, 83, 17, DD, 8)
    f.traco([(36, 77), (309, 77)], tinta, 2)
    f.ret(43, 98, 257, 205, luz, 10)
    f.ret(98, 251, 151, 51, tinta, 23)
    f.ret(157, 212, 33, 60, CO_CLARO, 11)
    if esquerda:
        f.circulo(172, 165, 51, cabelo)
        f.ret(128, 158, 86, 69, GO, 32)
        f.poligono([(122, 178), (122, 145), (147, 123), (193, 121), (216, 147), (216, 161), (159, 156)], cabelo)
    else:
        f.ret(122, 125, 102, 125, cabelo, 45)
        f.ret(135, 151, 77, 83, PS, 38)
        f.poligono([(126, 168), (128, 143), (155, 124), (192, 125), (213, 148), (198, 151), (178, 143), (161, 161)], cabelo)

    f.texto(173, 323, 'FUNCIONÁRIO', 32, tinta, 700, ls=.025, al='c')
    f.traco([(43, 380), (300, 380)], tinta, 2)
    for x, espessura in [(44, 4), (56, 2), (63, 6), (74, 2), (84, 4), (95, 7), (109, 3), (121, 5)]:
        f.ret(x, 400, espessura, 19, tinta)
    f.texto(299, 388, 'MEI', 31, tinta, 700, ls=.08, al='r')

    cartao = f.im.crop((0, 0, 347, 453)).convert('RGBA')
    mascara = Image.new('L', cartao.size)
    ImageDraw.Draw(mascara).rounded_rectangle((2, 2, 343, 450), 33, fill=255)
    cartao.putalpha(mascara)
    return cartao


def equipe():
    f = Faixa(1, [CR])
    f.circulo(914, 677, 402, SD)
    f.poligono([(0, 915), (1080, 707), (1080, 1059), (0, 1258)], PS)
    f.ret(0, 1224, 1080, 126, CR)

    f.traco([(497, 589), (451, 598), (402, 637), (355, 726)], TE, 27)
    f.traco([(497, 589), (495, 619), (465, 652), (363, 727)], RU, 21)
    f.traco([(1115, 500), (898, 598), (796, 691)], TE, 35)
    f.traco([(1037, 510), (913, 557), (800, 688)], RU, 22)
    primeiro = cracha(OF, TE, SD, DD, True).rotate(13, Image.BICUBIC, expand=True)
    segundo = cracha(TE, OF, RU, DD, False).rotate(-12, Image.BICUBIC, expand=True)
    f.im.paste(primeiro, (148, 661), primeiro)
    f.im.paste(segundo, (540, 602), segundo)
    f.ret(322, 710, 33, 45, GO, 7)
    f.ret(786, 657, 33, 49, GO, 7)

    f.assinatura(84, 82, TE, DD)
    f.texto(990, 99, 'MEI EM 2027', 29, TE, 700, ls=.1, al='r')
    f.texto(79, 211, 'Sua equipe', 114, DD, 300, ls=-.045)
    f.texto(77, 310, 'pode crescer', 126, TE, ls=-.045)
    f.texto(84, 464, 'O MEI pode registrar', 43, DD, 400, 'poppins')
    f.texto(84, 514, 'até dois funcionários.', 44, DD, 600, 'poppins')
    arraste(f, 84, 1256, TE, 'E o plano de saúde?')
    return f.im


TX_CLARO = '#4a2a1e'
CO_CLARO = '#c98a63'


def exportar():
    destino = Path(__file__).resolve().parents[1] / 'capas'
    destino.mkdir(exist_ok=True)
    folha = Image.new('RGB', (1380, 623), OF)
    desenho = ImageDraw.Draw(folha)
    for indice, (letra, criar) in enumerate(zip('ABC', (fachada, faturamento, equipe))):
        imagem = criar()
        previa = imagem.resize((720, 900), Image.Resampling.LANCZOS)
        previa.save(destino / f'capa-{letra.lower()}.jpg', quality=86)
        x = 20 + indice * 460
        desenho.text((x + 2, 12), letra, font=fonte('sora', 700, 31), fill=TE)
        folha.paste(imagem.resize((420, 525), Image.Resampling.LANCZOS), (x, 62))
    folha.save(destino / 'tres-capas.jpg', quality=88)


if __name__ == '__main__':
    exportar()
