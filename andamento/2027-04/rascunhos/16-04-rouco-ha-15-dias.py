"""Rascunho de 16/04. Só a capa. Problema: a 15a barra corta na borda."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=6
o=chao(1,DD)+chao(2,GO)+chao(3,CR)+chao(4,TE)+chao(5,SD)+chao(6,DD)
# quinze barras, uma por dia: a voz que não volta
hs=[300,430,560,380,640,470,300,520,410,280,360,220,300,180,760]
b=''
for k,h_ in enumerate(hs):
    x=46+k*73; c=[CL,GO,PS][k%3] if k<14 else RU
    y=985-h_/2 if k<14 else 985-h_/2
    b+=rt(x,y,52,h_,26,c)
o+=g_(b)
o+=olho(A,96,'16/04, DIA MUNDIAL DA VOZ',GO)+box(A,146,tit('Rouco há mais<br>de 15 dias?',OF,122,800,1)+'<div style="height:16px"></div>'+tit('Não é charme.',CL,92,300,1))
render(__file__, o, N)
