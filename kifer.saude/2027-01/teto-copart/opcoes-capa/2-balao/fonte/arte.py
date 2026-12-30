"""Opção 2 de capa, 04/06/2027. O balão subiu com a conta e parou no teto. Foto de fundo feita com IA em baixa qualidade (balao-ia-miniatura.jpg), a parede e o teto passam para o slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=2
def em(c,x,y,r=0,s=1): return gt(c,f"translate({x} {y}) rotate({r}) scale({s})")
def ptx(x,y,t,s,c,w=500,a="start"): return f"<text x=\"{x}\" y=\"{y}\" text-anchor=\"{a}\" font-family=\"Poppins\" font-weight=\"{w}\" font-size=\"{s}\" fill=\"{c}\">{t}</text>"
EXP="Em alguns contratos, a soma das<br>coparticipações no mês tem um <b style=\"font-weight:700;color:%s\">limite</b>.<br>Passou dele, você não paga a diferença."

from PIL import Image, ImageFilter, ImageDraw
import numpy as np
aqui=pathlib.Path(__file__).resolve().parent
mini=np.asarray(Image.open(aqui/'balao-ia-miniatura.jpg').convert('RGB')).astype(float)
S=8.4; DX=150                                       # escala da miniatura e corte à esquerda
CEU=236                                              # fim da moldura do teto
# parede sem o balão: preenche o miolo com a cor dos dois lados e alisa
par=mini.copy()
for y in range(256):
    a,b=par[y,60:70].mean(0),par[y,150:160].mean(0); t=np.linspace(0,1,82)[:,None]; par[y,69:151]=a*(1-t)+b*t
def liso(a,raio): return Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((int(171*S),int(256*S)),Image.BICUBIC).filter(ImageFilter.GaussianBlur(raio)).crop((DX,0,DX+1080,1350))
wall=par.copy(); wall[:36]=par[36:44].mean(0)
W1=np.asarray(liso(wall,26)).astype(float)
W1[:,:,:]=W1*np.array([1.06,1.02,1.0])
teto=par.copy(); teto[19:]=par[10:18].mean(0); T1=np.asarray(liso(teto,30)).astype(float)
P=np.zeros((1350,2160,3)); P[:,:1080]=W1; P[:,1080:]=W1[:,-1:]          # a parede segue no slide 2
P[:CEU,:1080]=T1[:CEU]; P[:CEU,1080:]=T1[:CEU,-1:]
P+=np.random.default_rng(1).uniform(-.5,.5,P.shape)
pan=Image.fromarray(np.clip(P,0,255).astype('uint8')); d=ImageDraw.Draw(pan,'RGBA')
for y0,y1,c in ((168,172,(120,82,52,150)),(172,206,(233,214,184,255)),(206,210,(190,160,124,255)),(210,CEU,(222,200,166,255)),(CEU,CEU+5,(60,18,8,170))): d.rectangle((0,y0,2160,y1),fill=c)
som=Image.new('RGBA',pan.size,(0,0,0,0)); sd=ImageDraw.Draw(som)
sd.ellipse((640,60,1010,150),fill=(50,24,10,120)); sd.ellipse((640,170,1030,600),fill=(40,10,4,90)); sd.rectangle((0,CEU+4,2160,CEU+26),fill=(40,10,4,90))
pan=Image.alpha_composite(pan.convert('RGBA'),som.filter(ImageFilter.GaussianBlur(26)))
# balão: volume da foto, contorno nítido em curva
K=4; Z=1.14; cx,ty=740,104
def bez(p0,p1,p2,p3): t=np.linspace(0,1,60)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3)); return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
C=np.vstack([bez((672,104),(592,112),(546,210),(546,304)),bez((546,304),(546,430),(650,526),(730,554)),bez((750,554),(830,526),(934,430),(934,304)),bez((934,304),(934,210),(888,112),(808,104))])
no=np.array([(732,548),(748,548),(766,586),(740,578),(714,586)])
esc=lambda q:[((x-cx)*Z+cx,(y-ty)*Z+ty) for x,y in q]
m=Image.new('L',(1080*2,700*2)); md=ImageDraw.Draw(m); md.polygon([(x*2,y*2) for x,y in esc(C)],fill=255); md.polygon([(x*2,y*2) for x,y in esc(no)],fill=255); m=m.resize((1080,700),Image.LANCZOS)
tex=Image.open(aqui/'balao-ia-miniatura.jpg').convert('RGB').resize((int(171*S),int(256*S)),Image.BICUBIC).filter(ImageFilter.GaussianBlur(11)).crop((DX,0,DX+1080,700))
k=1/Z*.88; mx,my=740,318; Mx,My=740,(318-ty)*Z+ty                                    # puxa a textura para dentro, sem pegar a parede
tex=tex.transform((1080,700),Image.AFFINE,(k,0,mx-Mx*k,0,k,my-My*k),Image.BICUBIC)
tex=Image.fromarray(np.clip(np.asarray(tex).astype(float)*np.array([1.13,1.17,1.32])+6,0,255).astype('uint8'))
pan.paste(tex,(0,0),m); pan=pan.convert('RGB'); pan.save(aqui/'fundo.jpg',quality=94,subsampling=0)
o=img(0,0,2160,str(aqui/'fundo.jpg'))
o+=box(A,316,tit('Usou muito<br>o plano?',OF,66,300,1.1,'-.045em'),'width:480px')
o+=g_(tr('M740 646C744 690 736 740 741 792','#f0dcc0',4))
o+=box(A,776,f'<div style="font:800 226px/1 Sora;letter-spacing:-.052em;color:{GO};white-space:nowrap;transform-origin:649px 40px;transform:rotate(-6deg)">A conta</div>','width:1000px')
o+=g_(ci(741,800,11,'#f0dcc0'))
o+=box(A,1112,tit('pode ter teto',OF,112,800,1.0,'-.055em'),'width:980px')
g=X(2)
o+=pg(2,6,'#5a3320')+olho(g+A,430,'O QUE É',GO)+box(g+A,490,tit('Teto de<br>coparticipação',OF,118,800,1.0,'-.06em')+f'<div style="font:400 42px/1.5 Poppins;color:#f3dcc0;margin-top:44px">{EXP%GO}</div>','width:940px')
render(__file__,o,N)
