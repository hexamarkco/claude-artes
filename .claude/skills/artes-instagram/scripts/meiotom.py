"""Imagem pequena de IA, com fundo branco, vira recorte de revista em meio-tom, com fundo transparente e borda de papel.
Usado em março de 2027. Não combina com a base 2D lisa de hoje. Guarde para quando a ideia pedir colagem.

    python meiotom.py entrada.jpg saida.png [saturacao] [brilho]

fecha=[(x, y)] marca pontos de fundo branco presos dentro do objeto."""
from PIL import Image,ImageFilter,ImageDraw,ImageChops
import numpy as np, math, sys
def trata(src,out,S=6,p=11,borda=15,forca=.62,ang=28,fecha=(),lim=236,sat=1.,luz=1.16):
    im=Image.open(src).convert('RGB'); w,h=im.size
    # fundo: branco ligado à borda
    m=Image.new('RGB',(w+2,h+2),(255,255,255)); m.paste(im,(1,1)); f=m.copy()
    ImageDraw.floodfill(f,(0,0),(0,0,255),thresh=(255-lim)*3)
    for s in fecha: ImageDraw.floodfill(f,s,(0,0,255),thresh=(255-lim)*3)
    a=np.asarray(f); bg=(a[...,0]==0)&(a[...,1]==0)&(a[...,2]==255)
    k=Image.fromarray(((~bg)*255).astype('uint8')).crop((1,1,w+1,h+1))
    W,H=w*S,h*S; P=borda+40; 
    pad=lambda i,c:(lambda n:(n.paste(i,(P,P)),n)[1])(Image.new(i.mode,(W+2*P,H+2*P),c))
    K=k.resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(S*.55)).point(lambda v:255 if v>150 else 0)
    # sangra cor para fora da máscara, evita halo branco
    A=np.asarray(im).astype(float); M=(np.asarray(k)>0); M=np.asarray(Image.fromarray((M*255).astype('uint8')).filter(ImageFilter.MinFilter(3)))>0
    C=np.where(M[...,None],A,0); wgt=M.astype(float)
    for _ in range(5):
        def bl(z):
            q_=np.pad(z,1,mode='edge'); return sum(q_[1+a:q_.shape[0]-1+a,1+b:q_.shape[1]-1+b] for a in(-1,0,1) for b in(-1,0,1))/9
        ch=[bl(C[...,i]) for i in range(3)]; ww=bl(wgt); new=np.stack(ch,-1)/np.maximum(ww,1e-3)[...,None]
        ok=(wgt==0)&(ww>.02); C=np.where(ok[...,None],new,C); wgt=np.where(ok,1.,wgt)
    B=np.asarray(Image.fromarray(np.clip(C,0,255).astype('uint8')).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(S*.28))).astype(float)
    lum=(B*[.3,.59,.11]).sum(2); lo,hi=np.percentile(lum[np.asarray(K)>0],[4,93]); t=np.clip((lum-lo)/(hi-lo),0,1)
    yy,xx=np.mgrid[0:H,0:W]; q=math.radians(ang); u=(xx*math.cos(q)+yy*math.sin(q))/p; v=(-xx*math.sin(q)+yy*math.cos(q))/p
    d=np.sqrt((u-np.round(u))**2+(v-np.round(v))**2); r=(1-t)**.85*.74
    e=np.clip((r-d)*p/1.6+.5,0,1)[...,None]
    B=B*sat+lum[...,None]*(1-sat); claro=np.clip(B*luz+14,0,255); escuro=B*np.array([.52,.44,.40])
    out_=claro*(1-e*forca)+escuro*e*forca
    rgb=pad(Image.fromarray(np.clip(out_,0,255).astype('uint8')),(0,0,0)); KP=pad(K,0)
    if borda: bd=KP.filter(ImageFilter.MaxFilter(borda*2+1)).filter(ImageFilter.GaussianBlur(8)).point(lambda v:255 if v>120 else 0).filter(ImageFilter.GaussianBlur(.8))
    R=Image.new('RGBA',KP.size,(0,0,0,0))
    if borda: R.paste((251,246,239,255),(0,0),bd)
    x=rgb.convert('RGBA'); x.putalpha(KP.filter(ImageFilter.GaussianBlur(.9))); R.alpha_composite(x); R.save(out); print(out,R.size)
if __name__=='__main__':
    if len(sys.argv)<3: raise SystemExit(__doc__)
    trata(sys.argv[1],sys.argv[2],sat=float(sys.argv[3]) if len(sys.argv)>3 else .9,luz=float(sys.argv[4]) if len(sys.argv)>4 else 1.16)
