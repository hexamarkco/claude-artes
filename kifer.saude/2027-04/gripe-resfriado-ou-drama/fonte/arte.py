"""Carrossel de 09/04/2027. O título espirra na capa, e cada palavra age como a doença: GRIPE cai, RESFRIADO pinga, DRAMA vai para o palco."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *

N=6
o=chao(1,TE)+chao(2,CR)+chao(3,GO)+chao(4,EB)+chao(5,SD)+chao(6,TE)
def T(x,y,t,s,c,r=0,w=800): return f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" text-anchor="middle" font-family="Sora" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
def lista(i,L,y,c,ct,x=A,g=30,s=43): return box(X(i)+x,y,''.join(f'<div class="f" style="gap:30px;margin-bottom:{g}px">{ic(k,72,c)}<div style="font:600 {s}px/1.18 Poppins;letter-spacing:-.025em;color:{ct}">{t}</div></div>' for k,t in L),'width:900px')
# 1 o espirro, com gotas que passam para o slide 2
s=''
for x,y,t,z,r,c in ((112,1240,'A',170,-14,PS),(218,1176,'T',220,-6,GO),(352,1122,'C',280,8,CL),(530,1072,'H',350,-7,OF),(706,1014,'I',420,12,GO),(884,1064,'M',330,-10,OF)): s+=T(x,y,t,z,c,r)
for x,y,r,c in ((968,640,34,GO),(1068,540,62,CL),(1010,1250,26,PS),(1092,1190,50,GO)): s+=ci(x,y,r,c)
g=X(2)
for x,y,r,c in ((330,560,24,TE),(190,560,16,GO),(1000,560,20,CL),(1004,1270,46,GO),(900,1230,18,RU),(150,1262,20,CL)): s+=ci(g+x,y,r,c)
o+=clip(1,g_(ci(1000,1350,430,'#94361a')))+g_(s)
o+=olho(A,96,'ESPIRROU?',GO)+box(A,146,tit('Gripe, resfriado<br>ou drama?',OF,122,800,1))
# 2 gripe derruba
o+=pg(2,N,TE)+olho(g+A,96,'DERRUBA DE UMA VEZ',TE)
o+=g_(T(g+186,420,'G',280,TE,0)+T(g+372,424,'R',280,TE,5)+T(g+520,420,'I',280,TE,12)+T(g+648,426,'P',280,TE,28)+T(g+786,322,'E',280,RU,86))
o+=lista(2,[('lightning','Começa de repente'),('thermometer-hot','Febre e dor no corpo'),('bed','Cansaço que pede cama'),('speaker-high','Tosse seca que vem depois')],690,RU,DD,A,44,47)
# 3 resfriado pinga
g=X(3); o+=pg(3,N,TE)+olho(g+A,96,'NÃO DERRUBA, MAS IRRITA',TE)
o+=box(g+A-6,190,'Resfriado',f'font:800 186px/1 Sora;letter-spacing:-.065em;color:{DD};white-space:nowrap')
pin=''
for x,h_ in ((99,270),(420,120),(549,350),(770,190)): pin+=rt(g+x,300,35,h_,17,DD)+ci(g+x+17.5,300+h_+42,21,DD)
o+=g_(pin)
o+=lista(3,[('drop','Nariz escorrendo e muito espirro'),('waves','Garganta que coça antes de tudo'),('thermometer-cold','Pouca febre, ou nenhuma')],800,TE,DD,A,46,47)
# 4 drama no palco
g=X(4)
o+=g_(poli([(g+430,0),(g+650,0),(g+1010,640),(g+70,640)],'#3a2115')+f'<ellipse cx="{g+540}" cy="640" rx="470" ry="62" fill="{GO}"/>')
for k in range(3): 
    o+=g_(pa(f'M{g+k*54} 0h54v{860-k*170}q-27 46 -54 0Z',[TE,RU,TE][k])+pa(f'M{g+1080-(k+1)*54} 0h54v{860-k*170}q-27 46 -54 0Z',[TE,RU,TE][k]))
o+=g_(tx(g+534,618,'Drama',232,OF,800,ls='-.06em'))
o+=box(g,92,'E TEM O TERCEIRO TIPO',f'width:{W}px;text-align:center;font:700 25px Sora;letter-spacing:.17em;color:{GO}')
o+=pg(4,N,OF)
o+=lista(4,[('cooking-pot','Pede sopa e o controle da TV'),('speaker-low','Voz fraca só quando chega alguém'),('users-three','Já avisou em quatro grupos')],800,GO,OF,A+20)
# 5 o que fazer
g=X(5); o+=clip(5,g_(ci(g+1010,1230,360,'#dcc3a6')))
o+=pg(5,N,TE)+olho(g+A,96,'PARA UM DELES TEM VACINA',TE)
o+=box(g+A,150,tit('A da gripe,<br>todo ano.',DD,138,800,.98)+f'<div style="font:400 38px/1.42 Poppins;color:{TX};margin-top:30px;width:860px">Ela muda a cada ano e leva cerca de duas semanas para fazer efeito. Contra resfriado não existe, e contra drama também não.</div>')
o+=box(g+A,790,f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.05em;color:{TE};margin-bottom:26px">Procure um médico se</div>'+''.join(f'<div class="f" style="gap:22px;margin-bottom:20px">{ic(i,54,TE)}<div style="font:500 37px/1.25 Poppins;color:{DD}">{t}</div></div>' for i,t in (('wind','faltar ar'),('thermometer-hot','a febre não ceder em 3 dias'),('trend-down','melhorar e depois piorar'),('baby','for bebê, gestante ou idoso'))))
# 6
g=X(6); o+=clip(6,g_(T(g+800,1420,'!',900,'#94361a',12)))
o+=pg(6,N,GO)+olho(g+A,96,'DIAGNÓSTICO DE FAMÍLIA',GO)+box(g+A,150,tit('Marca quem é do time do drama.',OF,132,800,1)+f'<div style="font:400 40px/1.42 Poppins;color:#f3dcc0;margin-top:34px;width:800px">Vale para o marido, para a mãe e para você mesmo.</div>',f'width:896px')
o+=box(g+A,990,zp(mt=0,t='Precisa de um plano para a família?',s='Chama a Kifer no link da bio.'))+lock(g+A,1212,GO,OF)
render(__file__, o, N)
