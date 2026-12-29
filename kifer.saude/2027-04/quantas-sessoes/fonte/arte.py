"""Post completo de 02/04, sete lâminas. Pronto, aguardando ok."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=7
o=chao(1,TE)+chao(2,CR)+chao(3,GO)+chao(4,DD)+chao(5,CR)+chao(6,SD)+chao(7,TE)
# o infinito de sessões: faixa contínua que sai da capa e segue até o fim
def inf(cx,cy,a,b,n=200):
    P=[]
    for k in range(n+1):
        t=2*math.pi*k/n; d=1+math.sin(t)**2; P.append((cx+a*math.cos(t)/d,cy+b*math.sin(t)*math.cos(t)/d))
    return P
P=inf(790,905,650,780,260); dd='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
L=[0]
for k in range(1,len(P)): L.append(L[-1]+math.dist(P[k],P[k-1]))
def no(s):
    s%=L[-1]
    for k in range(1,len(P)):
        if L[k]>=s: u=(s-L[k-1])/(L[k]-L[k-1]); return P[k-1][0]+u*(P[k][0]-P[k-1][0]),P[k-1][1]+u*(P[k][1]-P[k-1][1])
fx=tr(dd,GO,150)
m=30; bol=''; q=0
for k in range(m):
    x,y=no(L[-1]*(k+9.5)/m)
    if abs(x-790)<105 or abs(x-W)<52: continue
    q+=1; n=q; c=(TE,DD,RU)[q%3]
    bol+=ci(x,y,46,c)+tx(x,y+14,str(n),40,OF)
o+=clip(1,g_(ci(150,1290,520,'#94361a')),1)
o+=g_(fx)+g_(tr(f'M{no(L[-1]*.215)[0]:.0f} {no(L[-1]*.215)[1]:.0f} L{no(L[-1]*.285)[0]:.0f} {no(L[-1]*.285)[1]:.0f}',TE,178)+tr(f'M{no(L[-1]*.20)[0]:.0f} {no(L[-1]*.20)[1]:.0f} L{no(L[-1]*.30)[0]:.0f} {no(L[-1]*.30)[1]:.0f}',GO,150))+g_(bol)
o+=olho(A,96,'02/04, DIA MUNDIAL DO AUTISMO',GO)
o+=box(A,140,tit('Quantas sessões?','#f7e6d2',88,300,1.12)+tit('As que o médico<br>pedir.',OF,118,800,1.06))
# 2 sem teto
o+=pg(2,N,TE)+col(2,eb('PARA QUEM TEM AUTISMO',TE)+h('O plano não pode<br>limitar as sessões',DD,92),176)
it=lambda i,t:f'<div class="f" style="gap:22px;margin-bottom:26px"><div class="f" style="width:84px;height:84px;border-radius:50%;background:{TE};justify-content:center;flex:none">{ic(i,46,OF)}</div><div style="font:700 36px/1.12 Sora;letter-spacing:-.045em;color:{DD}">{t}</div></div>'
o+=box(X(2)+480,606,it('brain','Psicologia')+it('chat-circle-dots','Fonoaudiologia')+it('puzzle-piece' if 0 else 'hand-grabbing','Terapia ocupacional')+it('person-simple-walk','Fisioterapia'),'width:510px')
o+=box(X(2)+480,1066,'O STJ confirmou em março de 2026, no Tema 1.295.','width:480px;font:500 29px/1.42 Poppins;color:#7d5c47')
# 3 quem escolhe
o+=g_(tr('M'+' L'.join(f'{x+2700:.1f} {y*1.5-560:.1f}' for x,y in inf(0,1100,900,1000))+'Z','#deb465',210),'') if 0 else ''
o+=clip(3,g_(ci(X(3)+960,1290,470,'#dfb361')+ci(X(3)+960,1290,300,GO)))
o+=pg(3,N,TE)+col(3,eb('E QUEM ESCOLHE O MÉTODO?',TE)+f'<div style="font:800 210px/.88 Sora;letter-spacing:-.075em;color:{DD};margin-top:34px;margin-left:-8px">O médico.</div>'+p('ABA, Denver ou outro. Se o médico indicou, o plano tem que cobrir, com alguém que saiba aplicar.','#3f2415',54,42))
o+=box(X(3)+A,1130,f'<div style="font:600 30px/1.45 Poppins;color:{TE}">Regra da ANS desde julho de 2022</div><div style="font:500 27px/1.45 Poppins;color:#5a3a20;margin-top:6px">Resolução Normativa 539</div>')
# 4 o pedido
o+=pg(4,N,GO)+col(4,eb('O PAPEL QUE ABRE A PORTA',GO)+h('O que pedir para o médico escrever',OF,88))
li=lambda t,s:f'<div class="f" style="gap:28px;padding:27px 0;border-top:3px solid {SD}">{ic("check-circle",66,TE)}<div><div style="font:700 37px/1.15 Sora;letter-spacing:-.045em;color:{DD}">{t}</div><div style="font:400 29px/1.35 Poppins;color:{TX};margin-top:5px">{s}</div></div></div>'
o+=box(X(4)+A,560,f'<div class="f" style="justify-content:space-between;padding-bottom:26px"><div style="font:700 25px Sora;letter-spacing:.15em;color:{TE}">PEDIDO MÉDICO</div>{ic("stethoscope",50,TE)}</div>'+li('O diagnóstico','com o CID escrito')+li('Cada terapia, uma por uma','psicologia, fono, ocupacional')+li('Quantas horas por semana','ou quantas sessões')+li('O método','se ele quiser um específico'),f'width:896px;background:{OF};border-radius:26px 26px 0 0;padding:40px 44px 0;height:790px')
# 5 dez dias
o+=pg(5,N,TE)+col(5,eb('E NÃO DÁ PARA ESPERAR',TE)+f'<div style="font:800 640px/.8 Sora;letter-spacing:-.1em;color:{TE};margin:62px 0 0 -44px;white-space:nowrap">10</div>'+f'<div style="font:800 88px/1.04 Sora;letter-spacing:-.06em;color:{DD};margin-top:62px">dias úteis, no máximo</div>'+p('É o prazo da ANS para o plano marcar cada uma dessas terapias.',TX,26,39))
o+=box(X(5)+A,1186,'Na escola ou em casa, a cobertura não é obrigatória.','font:500 28px Poppins;color:#7d5c47')
# 6 disseram não
ps=lambda n,t,s:f'<div class="f" style="gap:36px;margin-top:46px"><div style="font:800 190px/.8 Sora;letter-spacing:-.09em;color:{TE};width:136px;flex:none">{n}</div><div><div style="font:800 46px/1.08 Sora;letter-spacing:-.055em;color:{DD}">{t}</div><div style="font:400 33px/1.4 Poppins;color:{TX};margin-top:10px">{s}</div></div></div>'
o+=pg(6,N,TE)+col(6,eb('DISSERAM NÃO?',TE)+h('Três passos, nesta ordem',DD,92)+'<div style="height:18px"></div>'+ps(1,'Peça a negativa por escrito','é um direito seu, com o motivo')+ps(2,'Guarde o protocolo','de cada ligação e de cada conversa')+ps(3,'Reclame na ANS','0800 701 9656, de segunda a sexta'))
# 7 fecho
o+=clip(7,g_(tr('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in inf(X(7)+690,1130,560,620))+'Z','#94361a',130)))
o+=pg(7,N,GO)+col(7,eb('DIVIDE ESSA INFORMAÇÃO',GO)+h('Marca quem vive essa rotina.',OF,118)+p('E conta aqui, já tentaram limitar as sessões de vocês?','#f3dcc0',34,42)+zp(t='Quer ver a rede de terapias?',s='Pergunta para a Kifer, link na bio.'))+lock(X(7)+A,1218,GO,OF)
render(__file__, o, N)
