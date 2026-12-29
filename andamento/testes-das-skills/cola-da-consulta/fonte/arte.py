"""Na consulta, colar pode. Peça de teste da skill, feita do zero em 29/12/2026.
Frase do post: você esquece metade do que ia perguntar, então leva cola.
Ideia: a cola da escola, em papel sanfona, que sai da capa e abre no slide 2. Termina com a nota da prova."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N = 5
LS = '-.03em'
o = chao(1, TE) + chao(2, GO) + chao(3, DD) + chao(4, SD) + chao(5, TE)

# papel sanfona: dobras alternadas, atravessa do 1 para o 2
def sanfona(x, y, larg, alt, n, sobe=70, c=(OF, SD)):
    s = ''; P = []
    for k in range(n):
        a, b = (0, sobe) if k % 2 == 0 else (sobe, 0)
        s += poli([(x+k*larg, y+a), (x+(k+1)*larg, y+b), (x+(k+1)*larg, y+b+alt), (x+k*larg, y+a+alt)], c[k % 2]); P.append((x+k*larg, y+a, y+b))
    return s, P
def manu(t, x, y, s, c, r): return plano(t, x, y, r, f'font:{s}px/1.35 Hand;white-space:nowrap;color:{c}')

# 1 capa: carteira escolar embaixo, cola saindo de baixo da prova
o += clip(1, g_(ci(120, 1180, 560, '#7b2711')))
o += box(A-6, 96, tit('Na consulta,', PS, 92, 300, 1.1, LS) + tit('colar<br>pode.', OF, 296, 800, .9, '-.03em'), 'white-space:nowrap')
s, D = sanfona(250, 800, 300, 400, 6, 84)
o += g_(s)
import math
inc = math.degrees(math.atan2(84, 300))
itens = [('desde<br>quando dói', 0), ('o que faz<br>piorar', 1)]
o += manu('desde<br>quando<br>dói', 294, 840, 58, TE, inc) + manu('o que<br>faz<br>piorar', 590, 920, 58, DD, -inc)
# 2 a cola aberta
o += pg(2, N, TE) + col(2, eb('VOCÊ ESQUECE', TE) + h('No carro você<br>lembra de tudo.<br>Lá dentro, dá branco.', DD, 78).replace('-.056em', LS) + p('A cola resolve. Escreve isto antes de ir.', TX, 24, 38), 203)
o += manu('remédio<br>que toma', X(2)+92, 934, 49, DD, -inc) + manu('alergia', X(2)+404, 900, 58, TE, inc)
o += box(X(2)+A, 1262, '', f'font:600 32px Poppins;color:{TE}')
o += manu('exame<br>que já fez', X(2)+692, 934, 47, DD, -inc)
# 3 as três perguntas, prova de escola
o += clip(3, box(X(3)+560, 190, '?', f'font:800 1250px/1 Sora;color:#3d261a'))
o += pg(3, N, GO) + col(3, eb('AS QUE CAEM NA PROVA', GO) + h('Não sai de lá sem perguntar', OF, 92).replace('-.056em', LS))
for k, (a, b) in enumerate((('O que eu tenho?', 'e se pode ser outra coisa'), ('O que eu faço agora?', 'remédio, exame, repouso'), ('Quando eu volto?', 'e o que me faz voltar antes'))):
    y = 560 + k*232
    o += box(X(3)+A, y, f'<div style="font:800 190px/.8 Sora;letter-spacing:-.06em;color:{(CL, GO, PS)[k]};width:170px;text-align:center;flex:none">{k+1}</div><div><div style="font:800 58px/1.05 Sora;letter-spacing:{LS};color:{OF}">{a}</div><div style="font:400 36px/1.4 Poppins;color:{SD};margin-top:10px">{b}</div></div>', 'display:flex;align-items:center;gap:34px;width:930px;height:180px')
# 4 cola para printar
o += clip(4, g_(rt(X(4)+70, 330, 940, 1090, 26, OF) + rt(X(4)+70, 330, 940, 120, 26, TE) + rt(X(4)+70, 420, 940, 30, 0, TE)))
o += pg(4, N, TE) + col(4, h('Tira print e preenche', DD, 72, 0).replace('-.056em', LS), 150)
o += box(X(4)+116, 366, 'MINHA COLA', f'font:800 40px Sora;letter-spacing:.12em;color:{OF}') + box(X(4)+640, 368, 'data ___/___', f'width:326px;text-align:right;font:500 34px Poppins;color:{PS}')
for k, t in enumerate(('O que eu sinto', 'Desde quando', 'Remédios que eu tomo', 'Alergias', 'Exames que eu já fiz', 'Quero perguntar')):
    y = 490 + k*136; o += box(X(4)+116, y, t, f'font:600 31px Poppins;color:{TE}') + g_(rt(X(4)+116, y+104, 848, 4, 2, CO))
# 5 nota
o += clip(5, g_(tr(f'M{X(5)+760} 628 C{X(5)+620} 640 {X(5)+560} 740 {X(5)+590} 840 C{X(5)+640} 990 {X(5)+1000} 980 {X(5)+1010} 790 C{X(5)+1015} 640 {X(5)+850} 590 {X(5)+690} 650', GO, 15)))
o += manu('10', X(5)+690, 655, 210, GO, -5)
o += pg(5, N, GO) + col(5, eb('NOTA DA CONSULTA', GO) + h('Quem já lembrou<br>da pergunta<br>só no elevador?', OF, 92).replace('-.056em', LS) + p('Comenta aqui qual foi.', PS, 26, 42))
o += box(X(5)+A, 1040, zp(mt=0, t='E para achar o médico?', s='Chama a Kifer no link da bio.')) + lock(X(5)+A, 1240, GO, OF)
render(__file__, o, N)
