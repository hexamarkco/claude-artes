"""Opção 3 de capa, 04/06/2027. Só letra. As palavras do uso vão sendo esmagadas embaixo do TETO, que continua no slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=2
def em(c,x,y,r=0,s=1): return gt(c,f"translate({x} {y}) rotate({r}) scale({s})")
def ptx(x,y,t,s,c,w=500,a="start"): return f"<text x=\"{x}\" y=\"{y}\" text-anchor=\"{a}\" font-family=\"Poppins\" font-weight=\"{w}\" font-size=\"{s}\" fill=\"{c}\">{t}</text>"
EXP="Em alguns contratos, a soma das<br>coparticipações no mês tem um <b style=\"font-weight:700;color:%s\">limite</b>.<br>Passou dele, você não paga a diferença."

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import glob
arq=[f for f in glob.glob(str(raiz/'marca/fontes/**/*'),recursive=True) if 'ora' in f.lower().split('/')[-1] and f.endswith(('.ttf','.woff2','.otf'))]; print(arq)
f=TTFont(next((a for a in arq if '800' in a or 'ExtraBold' in a),arq[0]))
if 'fvar' in f: f=instantiateVariableFont(f,{'wght':800})
gs=f.getGlyphSet(); cm=f.getBestCmap()
def letras(t,x,y,w,h_,c,esp=-20):
    """texto em curva, esticado para caber exatamente na caixa x, y, w, h_"""
    px=0; P=[]; x0=y0=1e9; x1=y1=-1e9
    for ch in t:
        n=cm[ord(ch)]; b=BoundsPen(gs); gs[n].draw(b); s=SVGPathPen(gs); gs[n].draw(s); a,bb,cc,d=b.bounds
        P.append((px,s.getCommands())); x0=min(x0,px+a); x1=max(x1,px+cc); y0=min(y0,bb); y1=max(y1,d); px+=gs[n].width+esp
    sx,sy=w/(x1-x0),h_/(y1-y0)
    return f'<g transform="translate({x-x0*sx} {y+y1*sy}) scale({sx} {-sy})" fill="{c}">'+''.join(f'<path transform="translate({p_} 0)" d="{d}"/>' for p_,d in P)+'</g>'
B=640
o=chao(1,TE)+chao(2,CR)+box(0,0,'',f'width:2160px;height:{B}px;background:{GO}')+box(0,B,'',f'width:2160px;height:22px;background:{DD}')
o+=box(A,92,tit('Usou muito o plano?<br>A conta pode ter',DD,74,300,1.08,'-.045em'),'width:900px')
q=letras('TETO',A,296,896,290,TE)
y=B+38
for t,h_,c in (('CONSULTA',13,CL),('EXAME',25,CL),('TERAPIA',44,CL),('RETORNO',76,CL),('EXAME',124,PS),('CONSULTA',236,OF)):
    q+=letras(t,A,y,896,h_,c); y+=h_+20+h_*.05
print('fim',y)
o+=g_(q)
g=X(2)
o+=pg(2,6,DD)+olho(g+A,98,'O QUE É',TE)+box(g+A,180,tit('Teto de<br>coparticipação',DD,118,800,1.0,'-.06em'),'width:930px')
o+=box(g+A,B+72,f'<div style="font:400 42px/1.5 Poppins;color:{TX}">{EXP%TE}</div>','width:930px')
o+=box(g+A,1010,f'<div style="font:300 58px/1.1 Sora;letter-spacing:-.045em;color:{DD}">O resto é</div>','width:900px')+g_(letras('PERDOADO',g+A,1096,896,166,TE))
render(__file__,o,N)
