"""Três propostas de capa para Consulta de pijama."""
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

PASTA = Path(__file__).resolve().parents[1]
RAIZ = next(p for p in PASTA.parents if (p / "marca").is_dir())
sys.path.insert(0, str(RAIZ / ".claude/skills/artes-instagram/scripts"))
from kit import (W, H, CL, CO, CR, DD, GO, OF, PS, RU, SD, TE, TX,
                 box, ci, fotografar, g_, gt, ic, img, lock, mao, pa, rt, tr, tx)


def texto(x, y, t, tam, cor, peso=800):
    return tx(x, y, t, tam, cor, peso, "start", "-.04em")


def etiqueta(x, y, fundo, cor, t):
    return box(x, y, ic("video-camera", 38, cor) + t,
               f"background:{fundo};color:{cor};font:700 27px Sora;"
               "letter-spacing:.07em;display:flex;align-items:center;gap:12px;"
               "border-radius:40px;padding:14px 23px;white-space:nowrap")


def entrada():
    # A fotografia da porta atravessa a borda direita. O painel é a placa do consultório.
    desenho = rt(0, 0, W, H, 0, PS)
    desenho += pa("M0 1095H1080V1350H0Z", CO)
    desenho += pa("M274 1350L627 1094H1055L1080 1180V1350Z", GO)
    desenho += rt(86, 273, 482, 594, 19, TE)
    desenho += rt(103, 291, 447, 558, 13, "none", f'stroke="{CL}" stroke-width="3"')
    desenho += ci(126, 320, 5, GO)+ci(521, 320, 5, GO)
    desenho += texto(130, 511, "A consulta", 80, OF, 300)
    desenho += texto(122, 648, "bateu", 137, OF)
    desenho += texto(128, 763, "à porta", 112, GO)
    desenho += tr("M131 801H485", CL, 3)
    porta = img(566, 209, 596, PASTA/"fonte/imagens/porta.webp")
    return (g_(desenho) + porta + etiqueta(120, 340, GO, DD, "POR VÍDEO")
            + lock(86, 80, TE, TE, 54) + mao("pode entrar", 154, 1193, 42, DD, -7)
            + g_(tr("M480 1199Q573 1199 635 1132M635 1132L633 1168M635 1132L600 1138", DD, 6)))


def camera():
    # Os raios prolongam a direção da lente sem disputar a leitura do título.
    s = rt(0, 0, W, H, 0, DD)
    s += pa("M369 572L1080 268V1350L369 1054Z", TX)
    for y in (503, 625, 796, 1110, 1240):
        s += tr(f"M1080 {y}L434 920", TE, 4)
    s += texto(80, 318, "A câmera", 144, OF, 300)
    s += texto(80, 476, "vê tudo?", 170, GO)
    s += texto(84, 968, "O que fica", 36, OF, 600)
    s += texto(84, 1016, "fora do quadro", 36, OF, 600)
    s += tr("M89 1064H215m-21-17 22 17-22 17", GO, 5)
    lente = img(348, 516, 825, PASTA/"fonte/imagens/lente.webp")
    return (g_(s) + lente + etiqueta(84, 88, TE, OF, "CONSULTA POR VÍDEO")
            + lock(82, 1210, GO, OF, 54))


def bilhete():
    papel = PASTA/"fonte/imagens/bilhete.webp"
    fundo = rt(0, 0, W, H, 0, GO)
    fundo += ci(1117, 331, 490, SD, 'opacity=".40"')
    fundo += tr("M-133 1315Q95 1104 246 1197T608 1265Q881 1190 1156 1227", CO, 5,
                'stroke-dasharray="14 20"')
    altura = 573
    legenda = texto(67, altura*.178, "BILHETE DA TELECONSULTA", 30, OF, 700)
    legenda += texto(56, altura*.417, "Da sala para", 90, TE, 300)
    legenda += texto(53, altura*.603, "a consulta", 114, DD)
    legenda += tr(f"M57 {altura*.688}H760", SD, 4)
    legenda += texto(57, altura*.773, "ORIGEM", 26, TE, 700)
    legenda += texto(56, altura*.870, "Sua casa", 43, DD)
    legenda += texto(345, altura*.773, "DESTINO", 26, TE, 700)
    legenda += texto(344, altura*.870, "Consulta por vídeo", 41, DD)
    legenda += tr(f"M247 {altura*.846}h60m-17-15 18 15-18 15", TE, 4)
    bilhete = img(0, 0, 1170, papel, f"height:{altura}px") + g_(legenda)
    bilhete = box(10, 418, bilhete, "width:1170px;transform:rotate(-9deg);transform-origin:0 0")
    fundo += tr("M806 1005Q885 974 920 903M920 903L916 942M920 903L888 927", TE, 5)
    return (g_(fundo) + bilhete + lock(90, 86, TE, TE, 54)
            + mao("pode ir de pantufa", 479, 1046, 38, TE, -9))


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
