"""Rascunho de 19/04. Só a capa."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=6
o=chao(1,SD)+chao(2,CR)+chao(3,DD)+chao(4,GO)+chao(5,CR)+chao(6,TE)
def bandeira(x,y,w,h_,c,c2=None,a=70):
    d=f'M{x} {y}C{x+w*.25} {y-a} {x+w*.36} {y+a} {x+w*.6} {y}S{x+w*.88} {y-a*.7} {x+w} {y+a*.1}V{y+h_+a*.1}C{x+w*.86} {y+h_-a*.7} {x+w*.8} {y+h_-a*.6} {x+w*.6} {y+h_}S{x+w*.25} {y+h_-a} {x} {y+h_}Z'
    return f'<path d="{d}" fill="{c}"/>'
o+=g_(bandeira(150,240,1240,740,RU)+rt(92,150,58,1300,29,DD)+ci(121,150,52,GO))
o+=box(230,330,tit('Plano barato',OF,112,800,1)+tit('demais?',OF,176,800,.98),'white-space:nowrap')
o+=box(230,760,tit('Pode ser golpe.',GO,72,600,1))
o+=box(230,1130,f'<div style="font:600 42px/1.3 Poppins;color:{DD}">4 sinais de alerta<br>antes de pagar</div>')
render(__file__, o, N)
