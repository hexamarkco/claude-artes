"""Nota da operadora (IDSS 2026), carrossel de janeiro de 2027. Tudo em 2D liso, sem foto.
Ideia: a nota saiu e passou voando. O boletim escondido da escola vira aviãozinho na capa, abre no slide 4
e volta no fim para o "responsável", que é o cliente, assinar. A régua escolar vai de 0 a 1, como a nota."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
from aviao import *
N = 7
def quadric(cor, s=60): return f'background-image:linear-gradient({cor} 2px,transparent 2px),linear-gradient(90deg,{cor} 2px,transparent 2px);background-size:{s}px {s}px;'
o = chao(1, RU, 1, quadric('#b95630')) + chao(2, CR, 1, quadric('#e9dfd3')) + chao(3, TE) + chao(4, GO, 1, quadric('#e3ba6d')) + chao(5, DD) + chao(6, SD) + chao(7, TE)

# ---------- 1 capa, o boletim virou aviãozinho e o bico entra no 2
def aviao(Nz, Aa, Bb, Cc, Dd, Kk):
    u1 = uni(Aa, Nz); u2 = uni(Cc, Nz)
    longe = tx(196, 122, 'BOLETIM', 132, TE, 800, 'start', '-.035em') + tx(890, 116, '2026', 62, CO, 700, 'start') + grade(60, 166, 1300, 430, (), 5)
    for x, y, t in ((330, 228, 'Saúde'), (385, 310, 'Rede')): longe += tx(x, y, t, 48, TX, 600, 'start', '-.03em')
    longe += f'<path d="M560 166V600" stroke="{LIN}" stroke-width="5"/>'
    perto = grade(-300, 40, 1400, 620, (), 4, '#cdb491') + tx(40, 172, 'NOTA', 118, TE, 800, 'start', '-.035em') + tx(388, 172, '?', 124, RU, 800, 'start')
    s = poli([Nz, Bb, Kk], '#b99a78') + poli([Nz, Kk, Cc], '#8f6a4c')
    s += faceta([Nz, Aa, Bb], OF, longe, Aa, u1, (.30, .92))
    return s + faceta([Nz, Cc, Dd], SD, perto, Cc, u2, (.13, .95))
o += g_(tr('M-30 818 C 40 718 150 718 176 788 C 196 848 104 860 112 788 C 122 718 214 702 306 692', GO, 8, 'stroke-dasharray="1 24"'))
o += g_(aviao((1312, 238), (-70, 60), (392, 446), (520, 536), (556, 896), (330, 676)))
o += box(A, 930, f'<div style="font:300 70px/1.05 Sora;letter-spacing:-.045em;color:#f8dccd">A sua operadora tirou nota.</div><div style="font:800 140px/.98 Sora;letter-spacing:-.05em;color:{OF};margin-top:14px">Você sabe<br><span style="color:{GO}">qual foi?</span></div>', 'width:940px')

# ---------- 2 e 3, a régua de 0 a 1 atravessa os dois e some embaixo da folha do 4
R0, RL, RY, RH = X(2) + 100, 1960, 1010, 170
rx = lambda v: R0 + RL * v
reg = rt(X(2) + 40, RY, X(4) + 120 - X(2) - 40, RH, 14, CO)
reg += rt(rx(.6), RY, RL * .2, RH, 0, PS) + rt(rx(.8), RY, RL * .2, RH, 0, OF)
for i in range(0, 101):
    a = 62 if i % 10 == 0 else 44 if i % 5 == 0 else 26
    reg += f'<path d="M{rx(i/100):.1f} {RY}v{a}" stroke="{DD}" stroke-width="{5 if i % 10 == 0 else 3}"/>'
for v, t in ((0, '0'), (.2, '0,2'), (.4, '0,4'), (.6, '0,6'), (.8, '0,8'), (.978, '1')): reg += tx(rx(v), RY + 128, t, 60, DD, 800)
o += g_(reg)
o += pg(2, N, TE) + col(2, eb('O BOLETIM EXISTE', TE) + h('Todo ano, a ANS dá nota às operadoras', DD, 84) + p('O nome é <b>IDSS</b>. O resultado mais novo<br>saiu em 28/12, com dados de 2025.', TX, 24, 36), 478)
o += box(X(2) + A, RY + RH + 26, 'a pior nota é 0', f'font:600 30px Poppins;color:{TX}')
o += pg(3, N, GO) + col(3, eb('A TURMA FOI BEM', GO) + f'<div style="font:800 280px/1 Sora;letter-spacing:-.045em;color:{OF};margin:8px 0 0 -14px;white-space:nowrap">73,7<span style="font-size:160px;color:{GO};margin-left:14px">%</span></div>' + f'<div style="font:800 56px/1.1 Sora;letter-spacing:-.045em;color:{OF};margin-top:16px">das operadoras ficaram nas duas melhores faixas.</div>' + p('Nota boa é comum. Sozinha, ela não<br>escolhe o plano por você.', PS, 22, 36), 178)
for v, t, fx in ((.6, '49,9%', 'segunda faixa'), (.8, '23,8%', 'primeira faixa')):
    c = PS if v == .6 else OF
    o += box(rx(v), RY - 132, f'<div style="font:500 28px/1 Poppins;letter-spacing:0;margin-bottom:12px">{fx}</div>{t}', f'width:{RL*.2}px;text-align:center;font:800 58px/1.1 Sora;letter-spacing:-.04em;color:{c}')
o += box(rx(.6) - 300, RY + RH + 26, 'a melhor nota é 1', f'width:{RL*.4+300}px;text-align:right;font:600 30px Poppins;color:{PS}')
o += box(X(3) + A, 1268, 'Fonte ANS, IDSS 2026, ano-base 2025.', f'font:500 23px Poppins;color:#dda78f')

# ---------- 4 a folha aberta, com as marcas da dobra
FX, FY, FW, FH = X(4) + 62, 176, 1050, 1100
def folha_aberta():
    c1, c2 = '#f5ecdf', '#efe3d2'
    s = rt(0, 0, FW, FH, 0, OF) + poli([(FW/2, 0), (0, 420), (0, 0)], c1) + poli([(FW/2, 0), (FW, 420), (FW, 0)], c2)
    s += poli([(FW/2, 0), (FW/2, FH), (310, FH)], c1) + poli([(FW/2, 0), (FW/2, FH), (768, FH)], '#f8f1e7')
    return s
lin = [('heartbeat', 'Cuidado com a saúde', 'prevenção e atendimento', '30%'), ('hospital', 'Rede e acesso', 'médicos, hospitais e serviços', '30%'), ('scales', 'Contas e satisfação', 'finanças e opinião de quem usa', '30%'), ('list-checks', 'Regras em dia', 'dados e deveres com a ANS', '10%')]
L = f'<div style="display:flex;justify-content:space-between;align-items:flex-end"><div style="font:800 76px/1.02 Sora;letter-spacing:-.045em;color:{DD}">O que entra<br>na nota</div><div style="font:700 25px Sora;letter-spacing:.14em;color:{TE};padding-bottom:12px">PESO</div></div><div style="height:5px;background:{DD};margin-top:26px"></div>'
for i, t, s, w in lin:
    L += f'<div class="f" style="height:156px;border-bottom:3px solid {LIN};gap:26px">{ic(i, 72, TE)}<div style="flex:1"><div style="font:700 42px/1.1 Sora;letter-spacing:-.04em;color:{DD}">{t}</div><div style="font:400 30px/1.3 Poppins;color:{TX};margin-top:6px">{s}</div></div><div style="font:800 68px/1 Sora;letter-spacing:-.05em;color:{TE if w != "10%" else CO}">{w}</div></div>'
L += f'<div style="margin-top:62px;border-top:4px solid {DD};width:560px;padding-top:12px;font:600 28px Poppins;color:{TX}">Assinatura do responsável</div>'
o += box(FX, FY, g_(folha_aberta()) + box(62, 60, L, f'width:856px'), f'width:{FW}px;height:{FH}px;transform:rotate(-1.4deg);transform-origin:50% 50%')
o += pg(4, N, TE)

# ---------- 5 mesma nota, planos diferentes
o += pg(5, N, GO) + col(5, eb('PONTO DE ATENÇÃO', GO) + h('A nota é<br>da operadora,<br>não do seu plano', OF, 88), 203)
def cart(x, nome, itens, f, c, c2, icc):
    s = f'<div style="font:800 52px/1 Sora;letter-spacing:-.045em;color:{c}">{nome}</div>'
    for n_, a, b_ in itens: s += f'<div class="f" style="gap:18px;margin-top:30px">{ic(n_, 58, icc)}<div><div style="font:500 26px/1.2 Poppins;color:{c2}">{a}</div><div style="font:700 33px/1.15 Sora;letter-spacing:-.035em;color:{c};white-space:nowrap">{b_}</div></div></div>'
    return box(x, 716, s, f'width:436px;height:428px;background:{f};border-radius:0 0 30px 30px;padding:40px 32px')
o += box(X(5) + A, 616, 'Mesma operadora, mesma nota', f'width:896px;height:100px;border-radius:30px 30px 0 0;background:{RU};display:flex;align-items:center;justify-content:center;font:800 42px Sora;letter-spacing:-.04em;color:{OF}')
o += cart(X(5) + A, 'Plano A', [('hospital', 'Hospital do seu bairro', 'atende'), ('bed', 'Internação', 'quarto só seu'), ('map-pin', 'Onde vale', 'no Brasil todo')], OF, DD, TX, TE)
o += cart(X(5) + A + 460, 'Plano B', [('hospital', 'Hospital do seu bairro', 'não atende'), ('bed', 'Internação', 'quarto dividido'), ('map-pin', 'Onde vale', 'só na sua região')], GO, DD, TX, TE)
o += box(X(5) + A, 1184, 'Exemplo ilustrativo. O que vale para você<br>está no seu contrato e na rede do seu plano.', f'font:400 30px/1.42 Poppins;color:{PS}')

# o aviãozinho volta no 6 e no 7, tom sobre tom
def vulto(x, y, k): return f'<g transform="translate({x} {y}) scale({k})" fill="{CO}">' + ''.join(poli(P, CO, f'opacity="{op}"') for P, op in (([(1312,262),(-70,84),(392,470)], .20), ([(1312,262),(392,470),(330,700)], .30), ([(1312,262),(520,560),(556,925)], .20))) + '</g>'
o += clip(6, g_(vulto(X(7) - 420, 960, 1)), 2)

# ---------- 6 onde consultar. A janela começa no 5
JX, JY, JW, JH = X(6) - 46, 520, 1034, 640
o += g_(rt(JX, JY, JW, JH, 34, OF) + pa(f'M{JX} {JY+92}V{JY+34}a34 34 0 0 1 34 -34H{JX+JW-34}a34 34 0 0 1 34 34V{JY+92}Z', TE) + ''.join(ci(X(6) + 62 + 40*i, JY + 46, 12, c) for i, c in enumerate((GO, CL, PS))))
o += box(X(6) + 210, JY + 18, 'gov.br/ans', f'width:700px;height:56px;border-radius:28px;background:{RU};padding:0 28px;font:600 30px/56px Poppins;color:{OF}')
num = lambda n_: f'<div class="f" style="width:74px;height:74px;border-radius:50%;background:{GO};justify-content:center;flex:none;font:800 40px Sora;color:{DD}">{n_}</div>'
pas = lambda n_, a, b_: f'<div class="f" style="gap:26px;align-items:flex-start;margin-bottom:34px">{num(n_)}<div style="flex:1"><div style="font:500 28px/1.3 Poppins;color:{TX}">{a}</div>{b_}</div></div>'
tt = lambda t: f'<div style="font:700 38px/1.16 Sora;letter-spacing:-.04em;color:{DD};margin-top:4px">{t}</div>'
campo = f'<div class="f" style="margin-top:14px;gap:16px"><div class="f" style="width:460px;height:84px;border:4px solid {CO};border-radius:16px;padding:0 24px;font:500 32px Poppins;color:{TX};gap:8px">Nome da operadora<span style="width:4px;height:44px;background:{RU};display:block"></span></div><div class="f" style="height:84px;border-radius:16px;background:{TE};padding:0 30px;font:700 32px Sora;letter-spacing:-.03em;color:{OF}">Consultar</div></div>'
o += box(X(6) + A - 32, JY + 134, pas(1, 'Procure por', tt('Programa de Qualificação<br>de Operadoras')) + pas(2, 'Toque em', tt('Acesse o sistema para<br>conferir o desempenho')) + pas(3, 'Digite e veja a nota', campo), 'width:880px')

# ---------- 7 fechamento padrão
o += pg(6, N, TE) + col(6, eb('COMO VER A DA SUA', TE) + h('É grátis, no site<br>da ANS', DD, 96, 34), 203)
o += box(X(6) + A, 1192, 'As operadoras podem recorrer até 12/01,<br>então a nota ainda pode mudar.', f'font:500 30px/1.42 Poppins;color:{TX}')
o += pg(7, N, GO) + col(7, eb('ASSINATURA DO RESPONSÁVEL', GO) + tit('Quem assina<br>é você.', OF, 112, 800, 1.1, '-.05em').replace('style="','style="margin-top:20px;') + p('Antes de contratar, a gente olha<br>a nota, a rede e o contrato com você.', PS, 30, 40) + zp()) + lock(X(7) + A, 1218, GO, OF)
render(__file__, o, N)
