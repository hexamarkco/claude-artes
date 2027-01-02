"""Monta a faixa do carrossel com a capa da fachada e exporta os seis cortes."""

from pathlib import Path

from PIL import Image

from capas import fachada
from faixa_pillow import CR, DD, GO, OF, PS, RU, SD, TE, TX, Faixa, X


def limite(f):
    x = X(2)
    f.pagina(2, TE)
    f.texto(x + 105, 144, 'Teto de', 96, DD, 300, ls=-.045)
    f.texto(x + 101, 229, 'faturamento', 120, TE, ls=-.026)
    f.texto(x + 106, 374, 'Limite de receita bruta no ano', 37, DD, 400, 'poppins')

    # Placa com as duas medidas. As barras partem da mesma origem.
    f.ret(x + 107, 470, 890, 621, TE, 18)
    f.ret(x + 128, 492, 848, 578, CR, 10)
    f.circulo(x + 153, 516, 4, RU)
    f.circulo(x + 951, 516, 4, RU)
    inicio = x + 164
    largura_nova = 777
    largura_antiga = round(largura_nova * 81 / 110)
    f.texto(inicio + 20, 539, '2026', 33, TE, 700, ls=.075)
    f.ret(inicio, 593, largura_antiga, 121, PS, 5)
    f.texto(inicio + 19, 605, 'R$ 81 mil', 95, TE, ls=-.028)
    f.texto(inicio + 20, 747, 'PREVISTO PARA 2027', 33, TE, 700, ls=.068)
    f.ret(inicio, 801, largura_nova, 184, GO, 5)
    f.texto(inicio + 19, 830, 'R$ 110 mil', 133, DD, ls=-.031)

    f.texto(x + 108, 1142, 'O aumento depende da previsão<br>no Orçamento da União.', 35, DD, 400, 'poppins', 1.35)
    f.poligono([(x + 856, 1350), (x + 920, 1284), (x + 1236, 1284), (x + 1310, 1350)], SD)


def avental(f, x, y, cor, bolso, alca):
    f.caminho('M77 158 C59 68 78 43 101 43 C125 43 149 73 130 158 L116 158 C130 84 116 57 101 57 C84 57 77 99 90 158 Z', x, y, 1, alca)
    f.poligono([(x + 70, y + 144), (x + 138, y + 144), (x + 157, y + 237), (x + 195, y + 252), (x + 209, y + 500), (x, y + 500), (x + 15, y + 252), (x + 46, y + 237)], cor)
    f.traco([(x + 47, y + 246), (x - 32, y + 270)], alca, 11)
    f.traco([(x + 164, y + 246), (x + 236, y + 269)], alca, 11)
    f.ret(x + 55, y + 321, 99, 89, bolso, 8)
    f.traco([(x + 65, y + 335), (x + 144, y + 335)], alca, 3)


def equipe(f):
    x = X(3)
    f.circulo(x + 902, 733, 448, PS, so=3)
    f.pagina(3, TE)
    f.texto(x + 92, 151, 'DESDE 01/01/2027', 34, TE, 700, ls=.105)
    f.texto(x + 87, 219, 'Cabe mais gente', 105, DD, ls=-.025)
    f.texto(x + 90, 321, 'na equipe', 113, DD, 300, ls=-.042)

    f.ret(x + 466, 519, 736, 17, TE, 8)
    f.circulo(x + 477, 528, 11, TE)
    f.traco([(x + 633, 530), (x + 633, 547)], DD, 7)
    f.traco([(x + 896, 530), (x + 896, 591)], RU, 7)
    avental(f, x + 532, 500, TE, RU, DD)
    avental(f, x + 795, 547, CR, SD, RU)

    f.texto(x + 92, 535, 'até', 63, TE, 700, ls=-.029)
    f.texto(x + 59, 571, '2', 448, TE, ls=0)
    f.texto(x + 93, 1000, 'funcionários<br>registrados', 59, DD, ls=-.035, lh=1.09)
    f.texto(x + 93, 1172, 'Com salário mínimo ou piso da categoria.', 36, DD, 400, 'poppins')


def quem_entra(f):
    x = X(4)
    f.circulo(x + 769, 812, 509, SD, so=4)
    f.pagina(4, TE)
    f.texto(x + 92, 150, 'PLANO EMPRESARIAL PELO MEI', 31, TE, 700, ls=.095)
    f.texto(x + 85, 225, 'Quem pode<br>entrar no plano?', 103, DD, ls=-.028, lh=1.03)

    # A parede e a placa de atendimento voltam a aparecer do lado de dentro da loja.
    f.ret(x + 124, 539, 899, 558, RU, 22)
    f.ret(x + 134, 550, 878, 535, TE, 14)
    itens = [
        ('user', 'Você, titular do MEI'),
        ('users', 'Familiares elegíveis'),
        ('identification-badge', 'Funcionários registrados'),
    ]
    for indice, (icone, texto) in enumerate(itens):
        y = 653 + indice * 159
        f.circulo(x + 226, y, 49, PS)
        f.icone(icone, x + 226, y, 53, TE)
        f.texto(x + 308, y - 30, texto, 47, OF, 600, ls=-.027)
        if indice < len(itens) - 1:
            f.traco([(x + 181, y + 78), (x + 971, y + 78)], RU, 3)

    f.ret(x + 107, 1093, 1120, 21, RU, 5)
    f.texto(x + 122, 1193, 'Conforme o vínculo e as regras do contrato.', 35, DD, 400, 'poppins')


def comprovacao(f):
    x = X(5)
    f.circulo(x + 1014, 771, 505, TX, so=5)
    f.pagina(5, GO)
    f.texto(x + 92, 154, 'Antes de contratar', 94, OF, ls=-.025)

    # Folha de calendário sobre o balcão. O prazo é o próprio número da folha.
    f.ret(x + 118, 349, 902, 696, RU, 34)
    f.ret(x + 93, 335, 902, 684, CR, 28)
    f.ret(x + 94, 335, 900, 113, PS, 23)
    f.ret(x + 94, 405, 900, 43, PS)
    for anel in (253, 797):
        f.circulo(x + anel, 379, 23, TE)
        f.traco([(x + anel, 315), (x + anel, 378)], TE, 23)
    f.texto(x + 171, 479, 'NO MÍNIMO', 35, TE, 700, ls=.10)
    f.texto(x + 143, 503, '6', 440, TE, ls=0)
    f.texto(x + 477, 615, 'meses', 118, TE, ls=-.02)
    f.texto(x + 483, 750, 'de atividade<br>comprovada', 47, DD, 600, 'poppins', 1.26)
    f.traco([(x + 165, 920), (x + 923, 920)], SD, 4)

    f.texto(x + 92, 1178, 'Com inscrição no órgão competente e<br>cadastro regular na Receita Federal.', 36, OF, 400, 'poppins', 1.37)


def fechamento(f):
    x = X(6)
    f.icone('heart', x + 907, 294, 997, '#8f3c21', so=6)
    f.pagina(6, GO)
    f.texto(x + 92, 220, 'Compartilhe com<br>alguém que<br>tem MEI.', 99, OF, ls=-.04, lh=1.135)
    f.texto(x + 92, 580, 'Seu CNPJ pode ser uma opção para<br>contratar um plano de saúde.', 40, SD, 400, 'poppins', 1.42)
    f.contato(x + 92, 742, 'Quer entender suas opções?', 'Chama a Kifer, link na bio.', fundo=OF)
    f.assinatura(x + 92, 1218, GO, OF)


def exportar():
    faixa = Faixa(6, [PS, PS, GO, CR, DD, TE])
    fachada(faixa)
    limite(faixa)
    equipe(faixa)
    quem_entra(faixa)
    comprovacao(faixa)
    fechamento(faixa)

    pasta = Path(__file__).resolve().parents[1]
    faixa.salvar(pasta)
    largura, altura = 400, 500
    previa = Image.new('RGB', (3 * largura + 48, 2 * altura + 36), OF)
    for indice in range(6):
        imagem = faixa.im.crop((X(indice + 1), 0, X(indice + 2), 1350))
        miniatura = imagem.resize((largura, altura), Image.Resampling.LANCZOS)
        posicao = (12 + indice % 3 * (largura + 12), 12 + indice // 3 * (altura + 12))
        previa.paste(miniatura, posicao)
    previa.save(pasta / 'fonte' / 'previa.jpg', quality=91)


if __name__ == '__main__':
    exportar()
