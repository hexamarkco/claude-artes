# Segunda leva de artes de indicação (5 a 8). Uso: python3 artes_05_a_08.py [5 6 7 8]
import sys,math,random
from artes_01_a_04 import *
import numpy as np
CORAL='#D9704C'
def crop(src,box_,w,h,name):
    im=Image.open(f'{S}/{src}').convert('RGB').crop(box_).resize((w*2,h*2),Image.LANCZOS); im.save(f'{T}/{name}.jpg',quality=94); return f'{T}/{name}.jpg'
def rodape(y,c1,c2,c3): return logo(80,y,38,c1,c2)+t(700,y-1,'@kifer.saude',pop(500,30,c3,1.33),300,'right')
# ---------- 5. guarda-sol: a família embaixo do CNPJ ----------
def chinelo(cx,cy,s,sole,edge,strap,rot,mir=1):
    p='M0 -100 C34 -100 50 -72 48 -34 C46 0 36 22 38 52 C40 84 24 104 0 104 C-24 104 -38 84 -34 52 C-31 24 -44 4 -47 -32 C-50 -72 -34 -100 0 -100Z'
    g=lambda dx,dy:f'translate({cx+dx} {cy+dy}) rotate({rot}) scale({s*mir} {s})'
    return (f'<path d="{p}" transform="{g(9*s,13*s)}" fill="#8A5A2C" opacity=".35"/><path d="{p}" transform="{g(0,5*s)}" fill="{edge}"/><path d="{p}" transform="{g(0,0)}" fill="{sole}"/>'
      f'<g transform="{g(0,0)}" fill="none" stroke="{strap}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><path d="M-40 6 C-34 -26 -18 -50 -3 -60 C16 -48 34 -24 38 6"/></g><circle transform="{g(0,0)}" cx="-3" cy="-62" r="9" fill="{strap}"/>')
def a5():
    rng=np.random.default_rng(3); n=rng.normal(0,1,(1920,1080)); n2=np.asarray(Image.fromarray((rng.normal(0,1,(24,14))*40+128).clip(0,255).astype('uint8')).resize((1080,1920),Image.BICUBIC)).astype(float)-128
    a=np.array([238,214,170])[None,None]+(n*4.5+n2*.045)[...,None]*np.array([1,.95,.8]); Image.fromarray(a.clip(0,255).astype('uint8')).save(f'{T}/areia.png')
    b=img(f'{T}/areia.png',0,0,1080,1920)
    cx,cy,R_=540,150,790; N=16
    def P(r,a): return cx+r*math.cos(a),cy+r*math.sin(a)
    def seg(i,r0,r1,c,k=.955):
        a0=2*math.pi*i/N+math.pi/N; a1=a0+2*math.pi/N; am=(a0+a1)/2
        x0,y0=P(r1,a0); x1,y1=P(r1,a1); q=P(r1*k,am); u0=P(r0,a0); u1=P(r0,a1); v=P(r0*k,am)
        return f'<path d="M{u0[0]:.1f} {u0[1]:.1f} L{x0:.1f} {y0:.1f} Q{q[0]:.1f} {q[1]:.1f} {x1:.1f} {y1:.1f} L{u1[0]:.1f} {u1[1]:.1f} Q{v[0]:.1f} {v[1]:.1f} {u0[0]:.1f} {u0[1]:.1f}Z" fill="{c}"/>'
    m=Image.new('L',(1080,1920),0); ImageDraw.Draw(m).ellipse((cx-R_+34,cy-R_+60,cx+R_+34,cy+R_+60),fill=120); m=m.filter(ImageFilter.GaussianBlur(24)); sh=Image.new('RGBA',m.size,(90,45,15,0)); sh.putalpha(m); sh.save(f'{T}/somb5.png')
    fl=chinelo(186,1062,1.12,DARK,'#120A05',MUST,-7)+chinelo(312,1062,1.12,DARK,'#120A05',MUST,7,-1)+chinelo(506,1070,.98,CORAL,TERRA,CREAM,-6)+chinelo(616,1070,.98,CORAL,TERRA,CREAM,6,-1)+chinelo(810,1088,.74,TERRA,DEEP,MUST,-9)+chinelo(896,1088,.74,TERRA,DEEP,MUST,8,-1)
    b+=svg(fl)+img(f'{T}/somb5.png',0,0,1080,1920)
    b+=svg(''.join(seg(i,0,R_,TERRA if i%2 else '#74240F') for i in range(N))+''.join(seg(i,R_*.905,R_*.965,CREAM if i%2 else '#EADBC2') for i in range(N))+f'<circle cx="{cx}" cy="{cy}" r="30" fill="{CREAM}"/><circle cx="{cx}" cy="{cy}" r="14" fill="{MUST}"/>')
    b+=t(0,262,'TEM MEI OU EMPRESA?',cap(33,MUST),1080,'center')
    b+=t(0,326,'Coloca a família',sora(300,84,CREAM),1080,'center')
    b+=t(0,412,'embaixo do',sora(300,84,CREAM),1080,'center')
    b+=t(0,506,'seu CNPJ.',sora(800,184,CREAM,1.0,-.06),1080,'center')
    b+=t(0,1222,'O plano de saúde da família pelo CNPJ',pop(400,42,DARK,1.2),1080,'center')
    b+=t(0,1272,'costuma sair mais barato.',sora(800,70,TERRA,1.1,-.045),1080,'center')
    b+=t(0,1386,'Eu indico a <b style="font-weight:600">Luiza Kifer</b>',pop(400,42,DARK,1.2),1080,'center')
    b+=box(130,1462,820,132,DARK,66)+wa(148,1478,100)+t(284,1489,NUM,sora(800,78,CREAM,1.0,-.04))
    b+=rodape(1650,TERRA,DARK,DARK); render('05-familia-embaixo-do-cnpj','#EED6AA',b)
# ---------- 6. o grupo da família ----------
def balao(x,y,w,h,c,lado):
    tail=f'M{x+4} {y} L{x-24} {y} L{x+30} {y+44}Z' if lado=='L' else f'M{x+w-4} {y} L{x+w+24} {y} L{x+w-30} {y+44}Z'
    return shadow(x,y,w,h,30,10,.35,6,(0,0,0))+svg(f'<path d="{tail}" fill="{c}"/>')+box(x,y,w,h,c,30)+box(x if lado=='L' else x+w-40,y,40,40,c)
def a6():
    b='<div class="a" style="left:0;top:0;width:1080px;height:1920px;overflow:hidden">'+ks(-200,470,1150,'#331E10','transform:rotate(-14deg)')+'</div>'
    b+=box(0,0,1080,350,'#3C2414')
    b+=box(70,222,100,100,MUST,50)+svg(f'<path d="M120 246 L152 274 V302 H130 V282 H110 V302 H88 V274Z" fill="{TERRA}" stroke="{TERRA}" stroke-width="5" stroke-linejoin="round"/>')
    b+=t(196,226,'Grupo da família',sora(700,46,CREAM,1.15,-.03))+t(196,282,'mãe, tia, primos e você',pop(400,31,SAND,1.2))
    b+=balao(70,396,760,206,PAPER,'L')+t(104,412,'Tia',pop(600,32,TERRA,1.3))+t(104,456,'Gente, alguém conhece quem<br>entende de plano de saúde?',pop(400,44,DARK,1.32))
    b+=balao(350,640,660,176,MUST,'R')+t(392,668,'Eu conheço!',sora(800,102,TERRA,1.1,-.055))
    p=crop('luiza-whatsapp.png',(560,0,1246,480),700,490,'zap')
    b+=balao(270,850,740,762,MUST,'R')+img(p,290,870,700,490)
    b+=t(314,1368,'Luiza Kifer',sora(800,64,DARK,1.15,-.045))+t(316,1438,'Corretora de planos de saúde',pop(500,35,TERRA,1.25))
    b+=wa(314,1504,84)+t(416,1512,NUM,sora(800,66,DARK,1.0,-.04))
    b+=rodape(1652,MUST,CREAM,SAND); render('06-grupo-da-familia',DARK,b)
# ---------- 7. exame de vista: a letra miúda ----------
def a7():
    b='<div class="a" style="left:0;top:0;width:1080px;height:1920px;overflow:hidden">'+ks(-330,900,1250,'#903218','transform:rotate(-12deg)')+'</div>'
    b+=shadow(80,220,920,1130,34,60,.75,0,(255,214,150))+shadow(80,220,920,1130,34,24,.45,24)+box(80,220,920,1130,DARK,34)+box(104,244,872,1082,'#FFFDF8',18)
    def l(y,txt,s,ls=.02): return t(104,y,txt,f'font:800 {s}px/1 Sora;letter-spacing:{ls}em;color:{DARK}',872,'center')
    b+=l(290,'PLANO',206)+l(512,'DE SAÚDE',136)
    b+=box(230,672,620,12,TERRA,6)
    b+=l(708,'TEM LETRA',100,.05)+box(230,824,620,12,MUST,6)+l(862,'MIÚDA',62,.22)
    mi=['REAJUSTE  ·  REDE  ·  COPARTICIPAÇÃO  ·  ABRANGÊNCIA','ACOMODAÇÃO  ·  PRAZOS  ·  FAIXA ETÁRIA  ·  REEMBOLSO','CARTEIRINHA  ·  DEPENDENTES  ·  CONTRATO  ·  ADITIVO','REAJUSTE  ·  REDE  ·  ABRANGÊNCIA  ·  FAIXA ETÁRIA','PRAZOS  ·  CONTRATO  ·  DEPENDENTES  ·  REEMBOLSO']
    for i,m in enumerate(mi): b+=t(104,964+i*62,m,f'font:600 {23-i*2.4:.1f}px/1 Poppins;letter-spacing:.1em;color:#8B7A6C',872,'center')
    # lupa
    X,Y,Rr=610,1140,214
    b+=svg(f'<g transform="translate({X} {Y}) rotate(40)"><rect x="{Rr+10}" y="-30" width="270" height="60" rx="30" fill="#3A0F05" opacity=".28" transform="translate(10 20)"/><rect x="{Rr-4}" y="-20" width="50" height="40" fill="{MUST}"/><rect x="{Rr+34}" y="-32" width="250" height="64" rx="32" fill="{CORAL}"/></g>')
    b+=shadow(X-Rr,Y-Rr,2*Rr,2*Rr,Rr,22,.5,16)+svg(f'<circle cx="{X}" cy="{Y}" r="{Rr}" fill="{DARK}"/><circle cx="{X}" cy="{Y}" r="{Rr-20}" fill="{CREAM}"/><path d="M{X-160} {Y-72} A176 176 0 0 1 {X-72} {Y-160}" stroke="#fff" stroke-width="13" stroke-linecap="round" fill="none"/>')
    b+=t(X-190,Y-84,'A Luiza',sora(800,84,TERRA,1.0,-.05),380,'center')+t(X-190,Y+14,'lê com você.',sora(700,52,DARK,1.1,-.04),380,'center')
    b+=wa(80,1452,104)+t(212,1450,NUM,sora(800,74,CREAM,1.0,-.04))+t(214,1530,'Fala com a Luiza Kifer, eu indico',pop(500,35,SAND,1.2))
    b+=rodape(1650,MUST,CREAM,SAND); render('07-letra-miuda',TERRA,b)
# ---------- 8. álbum de figurinhas ----------
def a8():
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="{2+7*max(0,1-math.hypot(x-1080,y-240)/760):.1f}" fill="#C85F3C"/>' for y in range(0,1920,34) for x in range((y//34%2)*17,1100,34))
    b=svg(dots)
    b+=t(80,232,'ÁLBUM DOS ACHADOS RAROS',cap(33,DARK))
    b+=t(76,282,'Achei a que',sora(300,96,CREAM))+t(74,374,'faltava!',sora(800,158,CREAM,1.0,-.06))
    def slot(x,y,w,h,num,txt): return svg(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#C25A38" stroke="{CREAM}" stroke-width="4" stroke-dasharray="14 11"/>')+t(x,y+26,num,sora(800,70,'#E39A7C',1.0),w,'center')+t(x,y+108,txt,f'font:600 32px/1.22 Poppins;color:{CREAM}',w,'center')
    b+=slot(716,590,294,208,'07','Vaga na<br>sombra')+slot(716,824,294,208,'12','Mesa livre<br>na sexta')+slot(716,1058,294,208,'31','Wi-Fi que<br>não cai')
    # figurinha
    p=crop('luiza-about.png',(405,0,1005,735),560,686,'fig')
    x,y,w,h=78,570,596,706
    o=shadow(x,y,w,h,24,22,.5,20)+box(x,y,w,h,PAPER,24)+img(p,x+18,y+18,560,686)+box(x+18,y+h-190,560,172,TERRA)+box(x+18,y+h-198,560,10,MUST)
    o+=t(x+18,y+h-178,'LUIZA KIFER',sora(800,68,CREAM,1.15,-.02),560,'center')+t(x+18,y+h-92,'Explica plano de saúde',pop(500,37,MUST,1.2),560,'center')
    o+=box(x+34,y+34,104,80,MUST,16)+t(x+34,y+44,'01',sora(800,50,DARK,1.15),104,'center')
    o+=box(x+18,y+h-18,560,18,PAPER)
    b+=f'<div class="a" style="left:0;top:0;width:1080px;height:1920px;transform:rotate(-3.5deg);transform-origin:376px 920px">{o}</div>'
    b+=box(0,1368,1080,552,DARK)
    b+=t(80,1404,'Precisa de plano? Essa eu indico.',sora(700,52,CREAM,1.1,-.035))
    b+=wa(80,1492,104)+t(212,1505,NUM,sora(800,80,MUST,1.0,-.04))
    b+=rodape(1652,MUST,CREAM,SAND); render('08-figurinha-rara',CORAL,b)
if __name__=='__main__':
    for n in sys.argv[1:] or '5678': globals()['a'+n]()
