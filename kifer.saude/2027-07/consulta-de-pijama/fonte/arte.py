"""Carrossel Consulta de pijama. Gera os seis JPGs e a prévia."""
from pathlib import Path
import sys

from PIL import Image

PASTA = Path(__file__).resolve().parents[1]
RAIZ = next(p for p in PASTA.parents if (p / "marca").is_dir())
sys.path.insert(0, str(RAIZ / ".claude/skills/artes-instagram/scripts"))
from kit import (W, H, CL, CO, CR, DD, GO, OF, PS, RU, SD, TE, TX,
                 box, chao, ci, clip, g_, gt, ic, icg, img, lock, olho, p,
                 pa, pg, render, rt, tit, tr, tx, X, zp)

N = 6
IMAGENS = PASTA / "fonte" / "imagens"


def texto(x, y, t, tam, cor, peso=800):
    return tx(x, y, t, tam, cor, peso, "start", "-.04em")


def etiqueta(x, y, fundo, cor, t):
    return box(x, y, ic("video-camera", 38, cor) + t,
               f"background:{fundo};color:{cor};font:700 27px Sora;"
               "letter-spacing:.07em;display:flex;align-items:center;gap:12px;"
               "border-radius:40px;padding:14px 23px;white-space:nowrap")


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
    lente = img(348, 516, 825, IMAGENS / "lente.webp")
    return (g_(s) + lente + etiqueta(84, 88, TE, OF, "CONSULTA POR VÍDEO")
            + lock(82, 1210, GO, OF, 54))



def desenho(i, conteudo):
    return clip(i, g_(gt(conteudo, f"translate({X(i)} 0)")))


def titulo(i, x, y, texto_, tamanho, cor):
    return box(X(i)+x, y, tit(texto_, cor, tamanho, 800, 1.015, "-.046em"),
               "white-space:nowrap")


def apoio(i, x, y, texto_, cor, tamanho=39):
    return box(X(i)+x, y, p(texto_, cor, 0, tamanho, 1.39), "white-space:nowrap")


def miolo():
    # O aro da capa aparece na esquerda. O mesmo traço vira o limite do quadro.
    s = pa("M0 1235H1080V1350H0Z", SD)
    s += tr("M96 1155V1102M96 931V762H226M994 762H828M994 1090V1155H864", TE, 7)
    o = desenho(2, s)
    o += img(X(2)+100, 616, 929, IMAGENS/"video.webp")
    o += olho(X(2)+124, 98, "DENTRO DO QUADRO", TE) + pg(2, N, TE)
    o += titulo(2, 120, 181, "A conversa<br>cabe na tela.", 110, DD)
    o += apoio(2, 126, 453, "Conte o que está sentindo, tire dúvidas<br>e converse sobre seus exames.", TX)
    return o


def presencial():
    # As barras do visor abrem espaço para a cena de exame.
    s = ci(748, 828, 574, TE, 'opacity=".09"')
    s += pa("M0 1235H1080V1350H0Z", SD)
    s += tr("M190 688H91V796M900 688H1000V796", TE, 7, 'opacity=".55"')
    o = desenho(3, s) + img(X(3)+103, 646, 889, IMAGENS/"exame.webp")
    o += olho(X(3)+92, 98, "FORA DO QUADRO", TE) + pg(3, N, TE)
    o += titulo(3, 89, 185, "Por vídeo, o exame<br>físico é limitado.", 90, DD)
    o += apoio(3, 92, 409, "O médico pode pedir uma consulta<br>presencial para completar a avaliação.", DD, 38)
    return o


def preparo():
    s = ci(-28, 966, 656, TE, 'opacity=".17"')
    s += tr("M782 227Q985 298 1009 456", GO, 5)
    s += tr("M994 429L1009 456L1022 426", GO, 5)
    o = desenho(4, s) + img(X(4)+15, 542, 1050, IMAGENS/"papel.webp")
    o += olho(X(4)+92, 98, "ANTES DA CHAMADA", GO) + pg(4, N, GO)
    o += titulo(4, 88, 190, "Deixe tudo<br>à mão.", 120, OF)
    o += apoio(4, 230, 715, "<b>Na mão</b><br>Resultados<br>e lista de<br>remédios.", DD, 41)
    o += apoio(4, 647, 715, "<b>No ambiente</b><br>Um lugar<br>reservado e<br>o link testado.", DD, 41)
    return o


def escolha():
    # Dois balões representam a decisão compartilhada.
    s = ci(1000, 1180, 650, CL, 'opacity=".18"')
    s += rt(91, 680, 719, 211, 96, TE)
    s += pa("M149 867Q149 927 105 954Q203 947 245 875Z", TE)
    s += texto(156, 800, "Prefiro presencial", 59, OF)
    s += rt(319, 971, 670, 177, 84, OF)
    s += pa("M929 1127Q940 1174 974 1195Q895 1190 856 1134Z", OF)
    s += texto(380, 1077, "Vamos combinar.", 52, TE)
    o = desenho(5, s) + olho(X(5)+92, 98, "SUA ESCOLHA", TE) + pg(5, N, TE)
    o += titulo(5, 90, 189, "Você também<br>pode pedir<br>presencial.", 106, DD)
    o += apoio(5, 94, 552, "Pode dizer isso na hora de marcar.", DD, 38)
    return o


def fechamento():
    g = X(6)
    coracao = f'<g opacity=".18">{icg("heart", 880, 312, 802, CL, 15, "fill")}</g>'
    o = desenho(6, coracao)
    o += pg(6, N, GO)
    o += box(g+92, 243, tit("Salve para antes<br>da próxima<br>consulta.", OF, 96, 800, 1.035, "-.05em")
             + p("Combine com o médico se o vídeo faz<br>sentido para o seu atendimento.", SD, 42, 40, 1.45)
             + zp(mt=51, t="Dúvida sobre o seu plano?", s="Chama a Kifer, link na bio."),
             "width:896px;white-space:nowrap")
    return o + lock(g+92, 1218, GO, OF)


def montar():
    faixa = "".join(chao(i, cor) for i, cor in enumerate([DD, CR, GO, RU, PS, TE], 1))
    faixa += miolo() + presencial() + preparo() + escolha() + fechamento()
    return faixa + clip(1, camera(), 2)


if __name__ == "__main__":
    destino = render(__file__, montar(), N)
    previa = Image.new("RGB", (1080, 900), OF)
    for i in range(1, N+1):
        with Image.open(destino / f"{i:02}.jpg") as slide:
            previa.paste(slide.resize((360, 450), Image.Resampling.LANCZOS),
                         (((i-1)%3)*360, ((i-1)//3)*450))
    previa.save(destino/"fonte"/"previa.jpg", quality=94, subsampling=0)
