"""Carrossel de 11/06/2027, véspera do Dia dos Namorados. Cartas de amor com vocabulário de plano de saúde, para tirar print. O batimento sai do envelope e passa para o slide 2, e os corações do 4 passam para o 5."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,TE)+chao(2,PS)+chao(3,GO)+chao(4,DD)+chao(5,CR)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def htx(x,y,t,s,c,a='middle',r=0): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Hand" font-size="{s}" fill="{c}" transform="rotate({r} {x} {y})">{t}</text>'
def cor(c,s=1): return gt(pa('M0 92C-140 6 -128 -92 -58 -92C-24 -92 -6 -70 0 -50C6 -70 24 -92 58 -92C128 -92 140 6 0 92Z',c),f'scale({s})')
# ------------------------------------------------ 1 envelope com a carta
g=0
carta=rt(-350,-560,700,760,10,OF)+rt(-326,-536,652,712,4,'none',f'stroke="{GO}" stroke-width="5"')
env_t=rt(-430,-90,860,700,18,RU)+poli([(-430,-80),(430,-80),(0,-420)],RU)+poli([(-406,-84),(406,-84),(0,-396)],'#9a3f1d')
env_f=poli([(-430,-82),(-430,470),(20,190)],CL)+poli([(430,-82),(430,470),(-20,190)],CL)+poli([(-430,476),(430,476),(0,130)],'#e0885d')+rt(-430,440,860,140,0,'#e0885d')
o+=clip(1,g_(em(env_t,540,900)+em(carta,540,730,-2)))
o+=box(A+100,262,f'<div style="transform:rotate(-2deg);text-align:center">'+tit('Quer ser<br>o meu',DD,80,300,1.06,'-.04em')+tit('contato de<br>emergência?',TE,94,800,.98,'-.05em').replace('<div style="','<div style="margin-top:14px;')+'</div>','width:696px')
o+=clip(1,g_(em(env_f,540,900)+em(cor(GO,1.0),540,1100,-6)))
o+=olho(A,72,'12/06, DIA DOS NAMORADOS',GO,23)
# batimento: sai do coração e atravessa
o+=g_(tr('M660 1100L770 1100L800 1030L846 1180L884 1066L906 1100L1140 1100L1168 1040L1200 1100L1300 1100',DD,12))
def rod(i,t,c): return box(X(i)+A,1238,f'<div class="f" style="gap:16px;font:600 30px/1 Poppins;color:{c}">{ic("camera",44,c)}{t}</div>','width:896px')
def topo(i,ce,cn): return pg(i,N,cn)+olho(X(i)+A,98,f'CARTA {i-1} DE 3',ce)
# ------------------------------------------------ 2 dependente
g=X(2)
o+=topo(2,TE,TE)
o+=box(g+A,170,tit('Eu te incluiria<br>como',DD,104,300,1.04,'-.045em')+tit('dependente',TE,152,800,1.0,'-.055em'),'width:930px')
cart=rt(-400,-190,800,420,30,TE)+rt(-400,-190,800,96,30,DD)+rt(-400,-126,800,32,0,DD)+tx(-352,-126,'PLANO A DOIS',34,GO,700,'start','.1em')
for k,(t,n) in enumerate((('titular','eu'),('dependente','você'))): cart+=ptx(-352,-34+k*112,t,28,PS,400)+tx(-352,16+k*112,n,54,OF,800,'start','-.04em')
cart+=ptx(60,-34,'vigência',28,PS,400)+tx(60,16,'para sempre',50,GO,800,'start','-.04em')+em(cor(CL,.62),290,148,10)
o+=clip(2,g_(em(cart,g+540,880+20,-4)))
o+=rod(2,'tira print e manda',DD)
# ------------------------------------------------ 3 rede
g=X(3)
o+=topo(3,TE,TE)
mapa=rt(0,0,896,600,26,CR)+''.join(tr(d,'#dccbb7',w) for d,w in(('M-10 180C200 150 330 260 520 230S800 120 910 150',30),('M210 -10C230 160 180 300 260 610',24),('M620 -10C600 200 690 380 640 610',24),('M-10 440C240 400 420 470 640 430S820 380 910 400',26)))+pa('M700 600C720 520 800 470 896 480L896 574C896 590 884 600 870 600Z',PS)
o+=f'<svg class="a" style="left:{g+A}px;top:556px" width="896" height="600"><clipPath id="m"><rect width="896" height="600" rx="26"/></clipPath><g clip-path="url(#m)">{mapa}</g></svg>'
def pino(x,y,s,c,ic_=None): return em(pa('M0 0C-70 -96 -104 -134 -104 -196C-104 -258 -56 -300 0 -300C56 -300 104 -258 104 -196C104 -134 70 -96 0 0Z',c)+em(cor(OF,.62),0,-190),x,y,0,s)
o+=clip(3,g_(pino(g+250,820,.42,CO)+pino(g+800,800,.42,CO)+pino(g+320,1100,.42,CO)+pino(g+860,1090,.42,CO)+pino(g+560,1050,1.0,TE)))
o+=box(g+A,160,tit('Procurei em toda<br>a rede credenciada.',DD,84,300,1.08,'-.045em')+tit('Só deu você.',TE,132,800,1.1,'-.055em'),'width:940px')
o+=rod(3,'tira print e manda',DD)
# ------------------------------------------------ 4 carência
g=X(4)
o+=topo(4,GO,GO)
o+=box(g+A,166,tit('Com você',OF,92,300,1.06,'-.045em')+tit('não tem<br>carência',GO,178,800,.94,'-.055em'),'width:940px')
amp=rt(-150,-250,300,36,12,CO)+rt(-150,214,300,36,12,CO)+pa('M-116 -214L116 -214C116 -90 30 -50 22 0C30 50 116 90 116 214L-116 214C-116 90 -30 50 -22 0C-30 -50 -116 -90 -116 -214Z',CR)+pa('M-92 214C-92 150 -50 130 0 130C50 130 92 150 92 214Z',CL)
for x,y,e,c,r_ in((880,610,.16,RU,-14),(930,520,.24,CL,8),(1010,556,.32,RU,-10),(1140,500,.42,CL,10),(1280,470,.28,GO,-8),(1366,520,.18,CL,12)): o+=g_(em(cor(c,e),g+x,y,r_))
o+=clip(4,g_(em(amp,g+540,890,90,1.0)+em(cor(TE,.5),g+540-172,890,-8)+em(cor(CL,.34),g+540+60,892,12)))
o+=box(g+A,1106,f'<div style="font:500 38px/1.42 Poppins;color:{PS}">Vale desde o primeiro dia.</div>','width:896px')
o+=rod(4,'tira print e manda',PS)
# ------------------------------------------------ 5 agora é sério
g=X(5)
o+=pg(5,N,TE)+olho(g+A,98,'AGORA É SÉRIO',TE)+box(g+A,150,tit('Coloca essa pessoa<br>no seu celular',DD,84,800,1.04,'-.045em'),'width:900px')
cel=rt(-190,-400,380,800,56,DD)+rt(-170,-380,340,760,40,GO)+rt(-50,-364,100,24,12,DD)+tx(0,-220,'19:02',96,DD,300,ls='-.05em')
cel+=rt(-146,-150,292,392,26,OF)+em(cor(TE,.19),-96,-104)+ptx(-64,-94,'Emergência',29,DD,600)+rt(-120,-62,240,3,0,SD)+ptx(-120,-14,'ligar para',26,CO,500)+tx(-120,40,'Amor',58,TE,800,'start','-.045em')+rt(-120,78,240,78,18,TE)+icg('phone',-60,117,44,OF)+ptx(-28,128,'ligar',32,OF,600)+rt(-120,184,170,10,5,SD)+rt(-120,208,120,10,5,SD)
o+=clip(5,g_(em(cel,g+800,830)))
def passo(y,t,s): return box(g+A,y,f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.04em;color:{TE}">{t}</div><div style="font:500 32px/1.45 Poppins;color:{DD};margin-top:12px">{s}</div>','width:470px')
o+=passo(590,'No iPhone','App Saúde, foto do perfil, Ficha Médica e Contatos de emergência.')+passo(832,'No Android','App Emergência, Suas informações e Contatos de emergência.')+passo(1074,'Nos dois','Ative a opção de mostrar com a tela bloqueada.')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'FELIZ DIA DOS NAMORADOS',GO)
o+=box(g+A,250,tit('Quem é o seu<br>contato?',OF,112,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Marca a pessoa aqui e vê se ela aceita.<br>Mãe e melhor amigo também valem.</div>'+zp(mt=46,t='Quer colocar o amor no plano?',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
