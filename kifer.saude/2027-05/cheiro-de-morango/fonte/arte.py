"""Carrossel de 31/05/2027, Dia Mundial sem Tabaco. O morango é o cigarro eletrônico, e a fumaça dele passa da capa para o slide 2. As etiquetas de sabor passam do 4 para o 5."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,PS)+chao(2,DD)+chao(3,GO)+chao(4,TE)+chao(5,SD)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def morango(c=RU,c2='#963b1a',sem=GO,folha=TE):
    q=pa('M0 300C-120 250 -270 60 -262 -90C-256 -190 -160 -226 0 -206C160 -226 256 -190 262 -90C270 60 120 250 0 300Z',c)
    q+=pa('M0 300C120 250 270 60 262 -90C258 -150 226 -186 172 -202C206 -40 130 180 0 300Z',c2)
    for y,xs in((-116,(-170,-85,0,85,170)),(-40,(-200,-128,-43,43,128,200)),(36,(-160,-85,0,85,160)),(112,(-116,-43,43,116)),(184,(-64,0,64))):
        for x in xs: q+=f'<ellipse cx="{x}" cy="{y}" rx="9" ry="15" fill="{sem}"/>'
    for r in(-64,-32,0,32,64): q+=em(pa('M0 30C-46 -10 -40 -90 0 -132C40 -90 46 -10 0 30Z',folha),0,-196,r)
    return q
def fumo(P,c): return ''.join(ci(x,y,r,c) for x,y,r in P)
# ------------------------------------------------ 1 capa
o+=box(A,92,tit('Cheiro de morango,',DD,79,300,1.05,'-.045em')+tit('nicotina<br>de verdade',TE,158,800,.93,'-.05em'),'width:960px')
F=((638,524,30),(690,540,42),(752,560,56),(830,584,72),(930,604,96),(1050,590,130),(1190,560,170),(1360,520,210),(1560,500,230),(1760,520,200),(1920,590,150),(2010,690,90),(1640,660,190),(1440,680,190),(1240,690,170),(1080,680,110),(980,674,78),(1820,690,150))
o+=g_(fumo(F,OF))
bico=rt(-44,-476,88,150,16,DD)+rt(-60,-344,120,54,14,EB)+rt(-28,-488,56,20,8,CO)
o+=clip(1,g_(em(bico+morango(),470,1010,14,1.06)))
# ------------------------------------------------ 2 na fumaça
g=X(2)
o+=pg(2,N,GO)+olho(g+A,98,'O QUE TEM NA FUMAÇA',GO)+box(g+A,146,tit('Não é só vapor',OF,104,800,1.0,'-.045em'),'width:930px')
o+=box(g+130,440,f'<div style="font:800 78px/1.2 Sora;letter-spacing:-.04em;color:{TE}">nicotina<br>metais pesados<br>formaldeído</div>','width:760px')
o+=box(g+A,960,f'<div style="font:500 40px/1.44 Poppins;color:{PS}">O cheiro doce esconde o resto. E o <b style="color:{GO}">formaldeído</b>, que também sai dali, é uma substância que pode causar câncer.</div>','width:880px')
# ------------------------------------------------ 3 vinte cigarros
g=X(3)
o+=pg(3,N,TE)+olho(g+A,98,'A CONTA',TE)+box(g+A,146,tit('Um pod pode ter<br>um maço dentro',DD,96,800,1.02,'-.04em'),'width:930px')
def cig(x,y,c=OF): return rt(x,y,54,250,6,c)+rt(x,y+166,54,84,6,CL)+rt(x,y+166,54,10,0,CO)+rt(x,y,54,16,6,DD)
k_=''
for r in range(2):
    for c in range(10): k_+=cig(g+332+c*66,430+r*286)
pod=rt(-70,-60,140,470,34,TE)+rt(-70,-60,46,470,30,'#9a3a1c')+rt(-46,-150,92,110,18,DD)+em(morango(CL,'#c4653a',GO,DD),0,150,0,.2)+ci(0,330,20,GO)
o+=clip(3,g_(k_+em(pod,g+176,550,0,1.0)+tx(g+296,730,'=',90,TE,800)))
o+=box(g+A,1052,f'<div style="display:flex;align-items:center;gap:30px"><div style="font:800 190px/.9 Sora;letter-spacing:-.06em;color:{TE}">20</div><div style="font:500 37px/1.4 Poppins;color:{DD}">cigarros. É a nicotina que<br>pode caber em um pod,<br>segundo o Inca.</div></div>','width:890px')
# ------------------------------------------------ 4 sabores
g=X(4)
o+=pg(4,N,GO)+olho(g+A,98,'O CARDÁPIO',GO)+box(g+A,146,tit('8 mil sabores,<br>um vício só',OF,114,800,1.0,'-.045em'),'width:930px')
S=(('morango',GO,92,440,-4),('algodão doce',PS,410,432,3),('menta',OF,110,580,4),('manga',CL,376,580,-3),('melancia',GO,630,574,4),('chiclete',OF,92,716,-3),('café com leite',CL,430,722,3),('uva',SD,130,858,4),('baunilha',PS,330,862,-3),('limão',GO,694,858,3))
def etq(x,y,t,c,r,s=54): return box(x,y,t,f'background:{c};color:{DD};font:700 {s}px/1 Sora;letter-spacing:-.03em;padding:24px 34px;border-radius:60px;white-space:nowrap;transform:rotate({r}deg)')
for t,c,x,y,r in S: o+=etq(g+x,y,t,c,r)
o+=box(g+A,1060,f'<div style="font:500 40px/1.44 Poppins;color:#f3dcc0">O sabor de sobremesa chama quem nunca fumou. Jovem que usa tem <b style="color:{GO}">mais chance de virar fumante</b>.</div>','width:890px')
# ------------------------------------------------ 5 proibido
g=X(5)
o+=pg(5,N,TE)+olho(g+A,98,'NÃO É SÓ CONSELHO',TE)+box(g+A,146,tit('No Brasil,<br>é proibido',DD,120,800,1.0,'-.045em'),'width:930px')
cx=rt(-250,-250,500,470,14,CO)+rt(-250,-250,500,90,14,CL)+rt(-250,-176,500,16,0,'#b4744f')+rt(-46,-250,92,90,0,GO)
for x,c,r in((-150,TE,-8),(-40,DD,4),(70,RU,-3),(166,GO,9)): cx=em(rt(-34,-130,68,240,20,c)+rt(-22,-186,44,66,10,EB),x,-260,r)+cx
cx+=''
sel=f'<rect x="-290" y="-74" width="580" height="148" rx="16" fill="{SD}" stroke="{TE}" stroke-width="14"/><rect x="-268" y="-52" width="536" height="104" rx="8" fill="none" stroke="{TE}" stroke-width="5"/>'+tx(0,26,'DESDE 2009',70,TE,800,ls='.01em')
o+=clip(5,g_(em(cx,g+540,852,0,.94)+em(sel,g+540,866,-9)))
o+=box(g+A,1100,f'<div style="font:500 38px/1.44 Poppins;color:{DD}">Não pode fabricar, importar, vender nem fazer propaganda. E não pode usar em lugar coletivo fechado. A regra é da <b style="color:{TE}">Anvisa</b>.</div>','width:890px')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'DÁ PARA PARAR',GO)
o+=box(g+A,250,tit('Tem ajuda de graça<br>no posto de saúde',OF,92,800,1.08,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Manda para quem vive dizendo<br>que é só um vaporzinho.</div>'+zp(mt=46,t='Prefere um médico da sua rede?',s='A gente procura, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
