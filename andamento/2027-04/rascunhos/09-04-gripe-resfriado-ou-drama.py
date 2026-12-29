"""Rascunho de 09/04. Só a capa e o começo do slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=6
o=chao(1,TE)+chao(2,CR)+chao(3,GO)+chao(4,EB)+chao(5,SD)+chao(6,TE)
def T(x,y,t,s,c,r=0,w=800): return f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" text-anchor="middle" style="font:{w} {s}px Sora;letter-spacing:-.05em" fill="{c}">{t}</text>'
# capa: o espirro
s=''
for x,y,t,z,r,c in ((120,1232,'A',170,-14,PS),(228,1168,'T',220,-6,GO),(352,1118,'C',280,8,CL),(530,1068,'H',350,-7,OF),(700,1010,'I',420,12,GO),(880,1060,'M',330,-10,OF)): s+=T(x,y,t,z,c,r)
for x,y,r,c in ((968,640,34,GO),(1062,560,58,CL),(1180,690,40,TE),(1130,1190,44,GO),(1010,1240,26,PS),(1260,560,26,GO),(1290,820,60,CL),(1420,650,34,RU),(1390,1010,24,GO),(1520,860,46,GO),(1660,700,20,CL),(1640,1040,30,TE),(1790,900,16,RU)): s+=ci(x,y,r,c)
o+=g_(s) 
o+=olho(A,96,'ESPIRROU?',GO)+box(A,146,tit('Gripe, resfriado<br>ou drama?',OF,122,800,1))
# 2 gripe caída
def lista(i,L,c,ct,y,ic_c): return box(X(i)+A,y,''.join(f'<div class="f" style="gap:26px;margin-bottom:24px">{ic(k,60,ic_c)}<div style="font:500 39px/1.2 Poppins;letter-spacing:-.02em;color:{ct}">{t}</div></div>' for k,t in L),'width:900px')
o+=pg(2,N,TE)+olho(X(2)+A,96,'DERRUBA DE UMA VEZ',TE)
g=''
for k,(ch,x,y,r) in enumerate((('G',1080+190,330,-9),('R',1080+372,352,7),('I',1080+505,372,16),('P',1080+660,392,38),('E',1080+850,420,84))): g+=T(x,y,ch,250,TE,r)
o+=box(0,0,f'<svg class="a" style="left:0;top:0;overflow:visible" width="10" height="10">{g}</svg>') if 0 else ''
# 3 resfriado pingando, 4 drama no palco
def frase(i,t,c,y): return box(X(i)+A,y,t,f'font:800 62px/1.06 Sora;letter-spacing:-.055em;color:{c};width:900px')
gx=X(2)
g=T(gx+190,372,'G',270,TE,0)+T(gx+372,376,'R',270,TE,6)+T(gx+520,372,'I',270,TE,14)+T(gx+640,380,'P',270,TE,30)+T(gx+775,300,'E',270,TE,88)
o+=g_(g)
render(__file__, o, N)
