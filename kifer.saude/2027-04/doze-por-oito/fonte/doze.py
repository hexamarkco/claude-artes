"""Gera doze.txt, o contorno do 12 em Sora 800 com cintura apertada. Só precisa rodar de novo para mudar a forma. Usa fonttools."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
aqui=pathlib.Path(__file__).resolve(); raiz=next(p for p in aqui.parents if (p/'marca').is_dir())
f=TTFont(raiz/'marca/fontes/Sora-800.ttf'); gs=f.getGlyphSet(); cm=f.getBestCmap(); S=860/f['head'].unitsPerEm; Y0=1240
def pts(ch):
    p=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(p); C=[]; cur=None
    def reta(b):
        for k in range(1,31): C[-1].append((cur[0]+(b[0]-cur[0])*k/30,cur[1]+(b[1]-cur[1])*k/30))
    for op,a in p.value:
        if op=='moveTo': C.append([a[0]]); cur=a[0]
        elif op=='lineTo': reta(a[0]); cur=a[0]
        elif op=='qCurveTo':
            for i in range(len(a)-1):
                c=a[i]; e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2)
                for k in range(1,9): t=k/8; C[-1].append(tuple((1-t)**2*cur[j]+2*t*(1-t)*c[j]+t*t*e[j] for j in (0,1)))
                cur=e
        elif op=='curveTo':
            c1,c2,e=a
            for k in range(1,17): t=k/16; C[-1].append(tuple((1-t)**3*cur[j]+3*t*(1-t)**2*c1[j]+3*t*t*(1-t)*c2[j]+t**3*e[j] for j in (0,1)))
            cur=e
        elif op=='closePath': reta(C[-1][0])
    return C
C={c:pts(c) for c in '12'}; bb={c:(min(q[0] for k in C[c] for q in k)*S,max(q[0] for k in C[c] for q in k)*S) for c in '12'}
vao=34; L=sum(b-a for a,b in bb.values())+vao; x=545-L/2; d=''
for ch in '12':
    a0,b0=bb[ch]; cx=b0-95 if ch=='1' else (a0+b0)/2
    for c in C[ch]:
        o=[]
        for a,b in c:
            y=Y0-b*S; g=math.exp(-((y-905)/150)**2); X=x-a0+cx+(a*S-cx)*(1-.30*g); o.append(f'{X:.1f} {y:.1f}')
        d+='M'+'L'.join(o)+'Z'
    x+=b0-a0+vao
aqui.with_name('doze.txt').write_text(d); print('ok',bb,L)
