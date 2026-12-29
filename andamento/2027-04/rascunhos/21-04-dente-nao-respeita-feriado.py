"""Rascunho de 21/04. Só a capa, boa."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=6
o=chao(1,GO)+chao(2,TE)+chao(3,CR)+chao(4,DD)+chao(5,SD)+chao(6,TE)
def dente(x,y,s,c,ex=''): # silhueta 1000x1100
    d='M500 96C420 40 300 0 200 14C70 34 0 150 8 310C16 450 78 540 104 690C126 820 128 1080 238 1096C356 1112 340 760 500 760C660 760 644 1112 762 1096C872 1080 874 820 896 690C922 540 984 450 992 310C1000 150 930 34 800 14C700 0 580 40 500 96Z'
    return f'<path d="{d}" fill="{c}" transform="translate({x} {y}) scale({s})" {ex}/>'
t=dente(110,480,.86,OF)
o+=f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><defs><clipPath id="dt">{dente(110,480,.86,"#000")}</clipPath></defs>{t}<g clip-path="url(#dt)"><rect x="0" y="480" width="1080" height="190" fill="{TE}"/></g>'+tx(540,632,'ABRIL',92,OF,800,ls='.06em')+tx(532,1040,'21',400,DD,800,ls='-.08em')+rt(300,420,44,150,22,DD)+rt(736,420,44,150,22,DD)+'</svg>'
o+=olho(A,96,'FERIADO DE TIRADENTES',TE)+box(A,146,tit('Dente não<br>respeita feriado',DD,118,800,1))
render(__file__, o, N)
