"""Bingo da saúde, carrossel de 07/04/2027. Tudo em 2D liso, sem foto.
Ideia: as bolas de bingo são letras do título na capa e a cartela é o conteúdo, feita para a pessoa printar e marcar.
O que observar: bolas gigantes que passam da capa para o slide 2, cartela como componente, resultado em barras, desafio no fim.
Estado em 29/12/2026: pronto, aguardando o ok deles. Não copie a estrutura em outro tema."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=5
o=chao(1,GO)+chao(2,TE)+chao(3,CR)+chao(4,SD)+chao(5,DD)
def bola(x,y,r,c,l='',f=OF,t=DD): 
    s=ci(x,y,r,c)
    if l: s+=ci(x,y,r*.66,f)+tx(x,y+r*.34,l,r*.95,t)
    return s
B_=''
B_+=bola(130,1290,250,'#dfb361')+bola(1010,60,300,'#dfb361')
B_+=bola(238,300,206,TE,'B')+bola(640,246,168,DD,'I',GO,DD)+bola(480,640,214,RU,'N')+bola(880,560,176,TE,'G',OF,TE)+bola(208,868,150,CL,'O',DD,OF)
B_+=bola(1090,1010,190,DD)+bola(1090,1010,120,GO)+bola(1010,190,96,CL)
o+=clip(1,g_(B_),1)
o+=clip(2,g_(ci(1090,1010,190,DD)+ci(1090,1010,120,TE)+ci(1010+0,190,96,CL)+ci(2080,1300,240,'#7b2911')))
o+=box(A,1022,tit('da saúde',DD,150,800,.95)+f'<div style="font:500 36px/1.3 Poppins;color:#3f2415;margin-top:22px">Quantas casas você marca hoje?</div>')
o+=clip(1,'')
# 2 cartela
casas=[('drop','Bebi água hoje'),('syringe','Vacina em dia'),('moon-stars','Dormi 7 horas'),('tooth','Fui ao dentista este ano'),('heartbeat','Medi a pressão'),('sneaker-move','Caminhei 30 minutos'),('clipboard-text','Fiz check-up'),('sun','Usei protetor solar'),('identification-card','Sei o nome do meu plano'),('orange','Comi fruta'),('device-mobile','Carteirinha no celular'),('hourglass','Fiz o exame que adiava'),('phone-call','Liguei para a minha mãe'),('drop-half','Sei o meu tipo de sangue'),('bell-slash','1 hora sem celular'),('smiley','Dei risada hoje')]
o+=box(X(2)+60,70,f'<div class="f" style="justify-content:space-between;width:960px"><div style="font:800 74px/1 Sora;letter-spacing:-.06em;color:{OF}">A sua cartela</div><div style="font:600 28px/1.25 Poppins;color:{GO};text-align:right">Tira o print, marca<br>e posta no story</div></div>')
ct=''
for k,(i,t) in enumerate(casas):
    a,b=k%4,k//4; bg,fg,icc=((OF,DD,TE),(GO,DD,TE))[(a+b)%2]
    ct+=f'<div class="a" style="left:{a*243}px;top:{b*268}px;width:231px;height:256px;border-radius:24px;background:{bg};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 14px;box-sizing:border-box">{ic(i,76,icc)}<div style="font:700 28px/1.13 Sora;letter-spacing:-.04em;color:{fg};margin-top:16px">{t}</div></div>'
o+=box(X(2)+60,186,ct,'width:960px;height:1070px')
o+=box(X(2)+60,1278,'@kifer.saude',f'width:960px;text-align:center;font:600 28px Poppins;color:{GO}')
# 3 resultado
o+=pg(3,N,TE)+col(3,eb('RESULTADO',TE)+h('Contou? Agora vê<br>quem você é',DD,88),150)
R_=[('0 a 5','A sua avó está preocupada',CL,360),('6 a 10','No caminho, falta marcar aquela consulta',GO,560),('11 a 15','O exemplo do grupo da família',RU,740),('16','Bingo! Ou mentiu,<br>igual no post de segunda',TE,1080)]
y=452
for a,t,c,w in R_:
    o+=g_(f'<path d="M{X(3)} {y}H{X(3)+w-98}a98 98 0 0 1 0 196H{X(3)}Z" fill="{c}"/>' if w<1080 else rt(X(3),y,W,196,0,c))
    f=DD if c in(GO,CL) else OF
    o+=box(X(3)+A,y,f'<div style="font:800 68px/1 Sora;letter-spacing:-.06em;color:{f};white-space:nowrap">{a}</div>'+('' if w<1080 else f'<div style="font:500 32px/1.3 Poppins;color:#f6dfc6;margin-left:44px;width:600px">{t}</div>'),'height:196px;display:flex;align-items:center')
    if w<1080: o+=box(X(3)+w+30,y,f'<div style="font:500 32px/1.3 Poppins;color:{TX}">{t}</div>',f'width:{W-w-30-60}px;height:196px;display:flex;align-items:center')
    y+=214
# 4 como marcar mais
o+=clip(4,g_(ci(X(4)+980,1240,330,'#dcc3a6')))
o+=pg(4,N,TE)+col(4,eb('FALTOU CASA?',TE)+h('Três que dá para marcar este mês',DD,96))
it=lambda i,t,s,c:f'<div class="f" style="gap:34px;margin-top:40px"><div class="f" style="width:150px;height:150px;border-radius:50%;background:{c};justify-content:center;flex:none">{ic(i,78,OF)}</div><div><div style="font:800 46px/1.08 Sora;letter-spacing:-.05em;color:{DD}">{t}</div><div style="font:400 32px/1.38 Poppins;color:{TX};margin-top:8px">{s}</div></div></div>'
o+=box(X(4)+A,540,it('clipboard-text','Check-up','a consulta e os exames que o médico pedir',TE)+it('syringe','Vacina','as do calendário são de graça no posto, com ou sem plano',RU)+it('tooth','Dentista','pelo plano, só se ele tiver a parte odontológica',DD),'width:900px')
# 5
o+=clip(5,g_(bola(X(5)+1000,1130,260,'#3d261a')+bola(X(5)+800,1330,120,'#4a3022')))
o+=pg(5,N,GO)+col(5,eb('DESAFIO',GO)+h('Posta a cartela<br>e marca a gente',OF,118)+f'<div style="font:800 62px/1 Sora;letter-spacing:-.05em;color:{GO};margin-top:44px">@kifer.saude</div>'+p('E chama aquele amigo que não passa<br>de três casas.',PS,30,40)+zp(t='Ainda sem plano?',s='Chama a Kifer no link da bio.'))+lock(X(5)+A,1218,GO,OF)
render(__file__, o, N)
