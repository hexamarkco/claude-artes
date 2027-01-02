"""Desenha a base da ficha "Consulta de pijama" (fundo, perna e textos) e as camadas das capas B e C.

Só precisa rodar se um texto, uma cor ou a perna mudar, e pede navegador (veja references/pipeline.md da skill).
Para juntar as imagens geradas com a base pronta, use scripts/montar_ficha.py, que só precisa de Pillow.
"""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir())
sys.path.insert(0, str(raiz/'.claude/skills/artes-instagram/scripts'))
from kit import *
N = 6
AQUI = pathlib.Path(__file__).resolve().parent
# a perna de pijama, um traço só da capa até o pé. Listras no sentido da perna, cor chapada
PERNA = ('M330 1170 L1750 1170 C2050 1170 2160 1060 2160 800 L2160 640 C2160 430 2330 330 2700 330 '
         'C3070 330 3240 430 3240 640 L3240 780 C3240 1040 3420 1150 3785 1150 C4150 1150 4330 1040 4330 780 '
         'L4330 600 C4330 400 4450 320 4730 320 C5010 320 5130 420 5130 640 L5130 1075')
def perna(): return ''.join(f'<path d="{PERNA}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="butt"/>' for w, c in ((200, TE), (172, OF), (124, TE), (96, OF), (48, TE), (20, OF)))

FUNDO = {1: GO, 2: CR, 3: CL, 4: SD, 5: DD, 6: TE}
o = ''.join(chao(i, c) for i, c in FUNDO.items())
# tom sobre tom: a cabeceira da cama na capa, a janela da chamada nos outros
o += clip(1, g_(rt(-160, 560, 1100, 900, 170, '#e2b767')))
o += clip(2, g_(rt(X(2)+560, -240, 900, 640, 90, '#eadfd2')))
o += clip(4, g_(ci(X(4)+540, 620, 520, '#dcc4a6')))
o += clip(1, g_(rt(-100, 1262, 2100, 200, 40, '#d8a957')))
o += clip(2, g_(rt(-100, 1262, 2100, 200, 40, '#e0d1bf')))
o += clip(5, g_(rt(X(5), 1268, W, 82, 0, '#43291c')))
# capa
o += box(A, 86, tit('Consulta<br>de pijama', TE, 172, 800, .98, '-.05em'), 'white-space:nowrap')
# a perna por cima dos fundos. As imagens geradas entram depois, por cima de tudo (montagem.json)
o += clip(1, g_(perna()), 5)
# 2
o += pg(2, N, TE) + box(X(2)+190, 190, tit('Vale como<br>consulta', DD, 118, 800, 1.0, '-.05em') + p('O atendimento por vídeo é lei desde 2022 e vale no Brasil todo. Fica no prontuário, igual à presencial.', TX, 36, 38), 'width:740px')
# 3
o += pg(3, N, DD) + box(X(3)+170, 490, tit('E a receita?', DD, 104, 800, 1.0, '-.05em') + p('Chega pelo celular, e o atestado também. Os dois precisam da <b>assinatura digital</b> do médico.', DD, 30, 40), 'width:740px')
o += box(X(3)+170, 985, f'{quad("seal-check", TE, OF, 104, 30)}<div style="font:600 34px/1.35 Poppins;color:{DD}">Foto de receita rabiscada<br>não é receita digital.</div>', f'width:740px;background:{OF};border-radius:28px;padding:34px;display:flex;align-items:center;gap:28px')
# 4
o += pg(4, N, TE) + box(X(4)+160, 190, tit('Vídeo não<br>aperta<br>barriga', DD, 112, 800, 1.0, '-.05em') + p('Se precisar examinar de perto,<br>o médico chama para a presencial.<br>Você também pode pedir.', TX, 30, 38), 'width:760px')
o += box(X(4)+160, 800, f'<div style="font:600 32px/1.4 Poppins;color:{TE}">Doença crônica? Presencial<br>pelo menos a cada 180 dias.</div>', 'width:740px')
# 5
o += pg(5, N, GO) + box(X(5)+168, 498, olho(0, 0, 'AÍ NÃO É VÍDEO', GO) + box(0, 46, tit('Ligue<br>192', OF, 150, 800, .98, '-.05em')) + box(0, 380, f'<div style="font:400 36px/1.46 Poppins;color:{OF}">Dor no peito de repente.<br>Boca torta.<br>Fala enrolada.<br>Um lado do corpo fraco.</div>', 'width:530px'))
# 6, fechamento padrão. Só os textos mudam
g = X(6)
o += clip(6, g_(rt(g+520, -260, 900, 900, 150, '#923c23')))
o += pg(6, N, GO) + olho(g+A, 204, 'E O SEU PLANO?', GO)
o += box(g+A, 250, tit('Tem consulta<br>por vídeo?', OF, 112, 800, 1.05, '-.045em') + f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Conta aqui se você já consultou<br>de pijama. A gente não julga.</div>' + zp(mt=46, t='Quer descobrir no seu plano?', s='Chama a Kifer, link na bio.'), 'width:896px')
o += lock(g+A, 1212, GO, OF)
# B. a sala de espera em que uma das cadeiras é a cama
cad = lambda x: rt(x, 800, 190, 190, 24, RU) + rt(x-10, 980, 210, 40, 14, TE) + rt(x+10, 1020, 16, 130, 0, DD) + rt(x+164, 1020, 16, 130, 0, DD)
esb = box(0, 0, '', f'width:{W}px;height:{H}px;background:{PS}') + g_(rt(0, 1140, W, 210, 0, CO) + cad(60) + cad(890) + rt(290, 700, 560, 330, 60, TE) + rt(330, 800, 480, 110, 50, OF) + ci(570, 790, 62, CO) + rt(290, 880, 560, 290, 40, GO))
tb = box(A, 110, tit('O próximo<br>é você', TE, 168, 800, .98, '-.05em')) + box(A, 470, 'Nem precisa levantar.', f'font:500 44px Poppins;color:{DD}')
# C. uma roupa só, metade jaleco e metade pijama, com uma fila de botões
lis = ''.join(rt(x, 0, 26, H, 0, TE) for x in range(560, W, 62))
esc = box(0, 0, '', f'width:{W}px;height:{H}px;background:{OF}') + g_(rt(540, 0, 540, H, 0, GO) + lis + pa('M540 0 L230 0 L400 330 L540 560Z', SD) + pa('M540 0 L850 0 L680 330 L540 560Z', RU) + ''.join(ci(540, y, 27, DD) for y in (650, 860, 1070, 1280)) + rt(596, 700, 440, 210, 24, TE))
tc = box(40, 752, tit('Consulta', TE, 104, 800, 1, '-.05em')) + box(618, 762, tit('de pijama', OF, 82, 800, 1, '-.05em'))
def camada(html):
    """texto com fundo transparente, pela diferença entre o fundo preto e o branco"""
    import numpy as np; from PIL import Image
    f = lambda cor: np.asarray(fotografar(box(0, 0, '', f'width:{W}px;height:{H}px;background:{cor}') + html, W)).astype(float)
    p_, b_ = f('#000'), f('#fff'); al = 255 - (b_ - p_).mean(2); rgb = np.where(al[..., None] > 0, p_*255/np.maximum(al[..., None], 1), 0)
    return Image.fromarray(np.dstack([rgb.clip(0, 255), al.clip(0, 255)]).round().astype('uint8'))
if __name__ == '__main__':
    fotografar(o, N*W).save(AQUI/'base.png', optimize=True)
    for n, t, e in (('b', tb, esb), ('c', tc, esc)):
        camada(t).save(AQUI/f'texto-{n}.png', optimize=True); fotografar(e, W).save(AQUI/f'esboco-{n}.png', optimize=True)
