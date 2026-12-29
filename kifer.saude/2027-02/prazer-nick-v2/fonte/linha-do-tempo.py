from PIL import Image,ImageDraw,ImageFont
import random
S=4;K='/mnt/project-files/.kifer-assets/';P='/mnt/project-files/post-nick-numeros/prazer-nick-slide-3.jpg'
F=lambda n,s:ImageFont.truetype(K+n+'.ttf',round(s*S))
im=Image.open(P).convert('RGB'); random.seed(1)
W,H,T0=1000,656,390
px=im.load()
for y in range(T0,T0+H):
    for x in range(30,1000):
        v=random.choice((-1,0,0,0,1)); px[x,y]=(239+v,231+v,218+v)
rg=im.crop((0,T0,1080,T0+H)).resize((1080*S,H*S),Image.NEAREST); d=ImageDraw.Draw(rg)
R=(138,46,20);D=(46,26,16);B=(74,36,22)
def txt(x,y,runs,anchor='ls',track=0):
    x*=S;y*=S
    tot=sum(f.getlength(c)+track*f.size for t,f,_ in runs for c in t)
    if anchor=='rs': x-=tot
    for t,f,c in runs:
        if track:
            for ch in t: d.text((x,y),ch,font=f,fill=c,anchor='ls'); x+=f.getlength(ch)+track*f.size
        else: d.text((x,y),t,font=f,fill=c,anchor='ls'); x+=f.getlength(t)
    return x/S
r=F('Poppins-400',25.5);b=F('Poppins-600',25.5)
E=[('2022','A gente se conheceu',[[('Pouco tempo depois já estávamos namorando',0)],[('e morando juntos.',0)]]),
('2022','Primeiro emprego juntos',[[('Eu trouxe a Luiza para o mercado. Éramos',0)],[('auxiliares administrativos',1),(' numa grande corretora.',0)]]),
('2023','Eu convenci a Luiza',[[('Ela ',0),('virou corretora',1),(', e eu segui como',0)],[('auxiliar administrativo.',0)]]),
('2024','Aí ela me convenceu',[[('Nasceu a nossa primeira filha, e ',0),('eu virei corretor',1),('.',0)],[('Estamos juntos nisso desde então.',0)]]),
('HOJE','A Kifer e a família crescendo',[[('Mais dois filhos e a nossa casa sendo construída.',0)]])]
y=34;step=135
d.rectangle((223.5*S,(y-10)*S,226.5*S,(y+4*step+66)*S),fill=(217,187,172))
for i,(a,t,ls) in enumerate(E):
    c=y-11
    for rad,col in((21,(224,202,186)),(13,R)): d.ellipse(((225-rad)*S,(c-rad)*S,(225+rad)*S,(c+rad)*S),fill=col)
    txt(183,y+6,[(a,F('Sora-800',42),R)],'rs',-.04)
    txt(270,y,[(t,F('Sora-800',35),D)],track=-.035)
    for j,l in enumerate(ls):
        e=txt(270,y+37+j*34,[(s,b if w else r,B) for s,w in l]); assert e<1000,(l,e)
    y+=step
im.paste(rg.resize((1080,H),Image.LANCZOS),(0,T0)); im.save('/mnt/project-files/post-nick-numeros/prazer-nick-slide-3-v3.jpg',quality=95,subsampling=0)
