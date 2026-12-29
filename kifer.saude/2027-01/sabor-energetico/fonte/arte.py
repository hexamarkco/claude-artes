import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
AQ = pathlib.Path(__file__).resolve().parent / 'imagens'
N = 7
raio = lambda x, y, e, c, r=0: gt(poli([(-60, -300), (190, -300), (70, -30), (230, -30), (-190, 420), (-60, 70), (-210, 70)], c), f'translate({x} {y}) rotate({r}) scale({e})')

# fundos
o = chao(1, GO) + chao(2, DD) + chao(3, DD) + chao(4, TE) + chao(5, GO) + chao(6, SD) + chao(7, TE)

# 1 capa. A lata é o título, o cartão sai de trás dela
o += clip(1, g_(raio(820, 640, 2.35, '#dfb468', 8)))
o += box(410, 84, f'''<div style="font:700 25px Sora;letter-spacing:.17em;color:{GO}">SÓ DESCONTO MESMO</div>
<div style="font:800 80px/1.0 Sora;letter-spacing:-.03em;color:{OF};margin-top:20px">cartão de<br>desconto</div>''', f'width:620px;height:400px;border-radius:34px;background:{DD};padding:44px 44px;text-align:right;transform:rotate(8deg)')
o += img(66, 206, 640, AQ / 'lata-plano.png', 'transform:rotate(-7deg)')
o += mao('parece,', 786, 800, 44, TE, -5) + mao('mas não é', 772, 874, 44, TE, -5)
o += box(806, 1212, f'<span>arraste</span>{ic("arrow-right", 34, DD, "bold")}', f'display:flex;align-items:center;gap:12px;font:500 30px Poppins;color:{DD}')

# 2 o meme
o += img(X(2) - 40, 748, 560, AQ / 'lata-dieta.png', 'transform:rotate(-6deg)') + img(X(2) + 470, 748, 560, AQ / 'lata-ferias.png', 'transform:rotate(3deg)')
o += col(2, eb('O MEME EXPLICA', GO) + h('Quem nunca<br>caiu numa?', OF, 112) + p('“Sabor energético” virou o jeito de falar do que lembra uma coisa, só que não é.', PS, 26, 36), 176, 850)
o += mao('válida até sexta', X(2) + 92, 632, 32, GO, -4) + mao('contém e-mail do chefe', X(2) + 540, 662, 32, GO, -4)

# 3 a lata gigante com a tabela, que entra no 2 e no 4
o += img(X(3) - 50, 0, 1180, AQ / 'lata-macro.png', 'height:1350px')
def linha(a, b, forte=False): return f'<div class="f" style="justify-content:space-between;border-top:3px solid {DD};padding:24px 0 23px"><span style="font:600 37px/1.2 Poppins;color:{DD}">{a}</span><span style="font:800 {58 if forte else 44}px/1 Sora;letter-spacing:-.04em;color:{TE if forte else DD}">{b}</span></div>'
o += box(X(3) + A, 176, f'''<div style="font:800 82px/1 Sora;letter-spacing:-.045em;color:{DD}">Informação<br>nutricional</div>
<div style="font:500 33px/1.4 Poppins;color:{TX};margin-top:20px">Cartão de desconto, porção de 1 mensalidade</div>
<div style="height:20px;background:{DD};margin:22px 0 0"></div>''' + linha('Desconto em consulta', 'contém') + linha('Cobertura do Rol da ANS', '0%', 1) + linha('Urgência garantida', '0%', 1) + linha('Internação garantida', '0%', 1) + linha('Prazo máximo de espera', '0%', 1) +
 f'''<div style="height:10px;background:{DD}"></div><div style="font:400 28px/1.42 Poppins;color:{TX};margin-top:20px"><b>Rol</b> é a lista do que o plano tem que cobrir, conforme<br>o tipo contratado. A tabela é brincadeira, os fatos não.</div>''', f'width:896px;border:6px solid {DD};border-radius:20px;padding:38px 40px 34px')

# 4 a lata acabou. O líquido escorre e vira o fundo do 5
liq = f'M{X(4)+690} 1142 C{X(4)+790} 1140 {X(4)+800} 1200 {X(4)+850} 1214 C{X(4)+930} 1236 {X(4)+990} 1150 {X(5)+4} 1120 L{X(5)+4} 1350 L{X(4)+250} 1350 C{X(4)+260} 1296 {X(4)+420} 1304 {X(4)+520} 1290 C{X(4)+640} 1274 {X(4)+700} 1240 {X(4)+690} 1142Z'
o += col(4, eb('HORA DO APERTO', GO) + h('E se precisar<br>operar?', OF, 112) , 176)
o += box(X(4) + A, 480, f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.04em;color:{GO}">Com o cartão</div><div style="font:400 36px/1.42 Poppins;color:{OF};margin-top:12px">A conta é sua. O cartão só dá o desconto que foi combinado.</div>', f'width:896px;background:{DD};border-radius:28px;padding:32px 40px 34px')
o += box(X(4) + A, 734, f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.04em;color:{TE}">Com plano hospitalar</div><div style="font:400 36px/1.42 Poppins;color:{TX};margin-top:12px">A operadora cobre a internação e o que está no Rol, passada a carência.</div>', f'width:896px;background:{OF};border-radius:28px;padding:32px 40px 34px')
o += g_(pa(liq, GO)) 
o += img(X(4) + 240, 826, 330, AQ / 'lata-plano.png', 'transform:rotate(97deg)')

# 5 nem vilão, nem plano
o += clip(5, g_(raio(X(5) + 830, 700, 2.5, '#dfb468', 10)))
o += col(5, eb('SEM BRIGA', TE) + h('Cartão não é vilão.<br>Só não é plano.', DD, 92) + p('Pode baratear consulta e exame.<br>Só não conte com ele para internar.', TX, 28, 38), 176)
def bloco(y, a, b): return box(X(5) + A, y, f'<div style="font:800 42px/1.1 Sora;letter-spacing:-.04em;color:{TE}">{a}</div><div style="font:400 37px/1.45 Poppins;color:{TX};margin-top:12px">{b}</div>', f'width:896px;background:{OF};border-radius:28px;padding:32px 40px 34px')
o += bloco(640, 'E a clínica popular?', 'Você paga cada atendimento. Também não é plano de saúde.')
o += bloco(906, 'Vai ter regra?', 'Em 2025, o STJ decidiu que a ANS deve regular esses cartões. Até dezembro de 2026, a regra ainda não tinha saído.')

# 6 a lupa, que passa para o 7
o += col(6, eb('COMO CONFERIR', TE) + h('Leia o rótulo<br>antes de assinar', DD, 98), 176)
def passo(y, n, a, b, w=780): return box(X(6) + A, y, f'<div style="font:800 96px/.9 Sora;letter-spacing:-.06em;color:{TE};width:92px;flex:none">{n}</div><div style="width:{w}px"><div style="font:700 40px/1.2 Sora;letter-spacing:-.03em;color:{DD}">{a}</div><div style="font:400 34px/1.42 Poppins;color:{TX};margin-top:6px">{b}</div></div>', 'display:flex;gap:24px')
o += passo(486, 1, 'Peça os números de registro', 'O da operadora e o do plano, na ANS.')
o += passo(638, 2, 'Pesquise em gov.br/ans', 'Procure por “Consultar dados<br>e planos da operadora”.')
o += passo(838, 3, 'Veja se tem internação', 'O plano ambulatorial não inclui.')
lx, ly = X(6) + 742, 1140
o += g_(tr(f'M{lx+128} {ly-110} L{X(7)+34} {ly-332}', DD, 58) + ci(lx, ly, 176, DD) + ci(lx, ly, 142, OF))
o += box(lx - 142, ly - 74, f'<div style="font:600 25px/1 Poppins;color:{TX}">registro</div><div style="font:800 92px/1 Sora;letter-spacing:-.05em;color:{TE};margin-top:4px">ANS</div>', 'width:284px;text-align:center')
o += box(X(6) + A, 1104, f'<div style="font:400 30px/1.4 Poppins;color:{TX}">Na dúvida, Disque ANS</div><div style="font:800 44px/1.2 Sora;letter-spacing:-.04em;color:{DD}">0800 701 9656</div>')

# 7 fechamento padrão
o += clip(7, g_(raio(X(7) + 860, 860, 2.3, '#94391c', 10)))
o += col(7, eb('AGORA CONFERE', GO) + h('Conhece alguém<br>que acha que<br>tem plano?', OF, 92) + p('Manda este post para a pessoa. E se a dúvida for sua, a gente confere com você.', PS, 30, 38) + zp(), 203)
o += lock(X(7) + A, 1208, GO, OF)
for i in range(2, 8): o += pg(i, N, {5: TE, 6: TE, 3: TE}.get(i, GO))
if __name__ == '__main__': render(__file__, o, N)
