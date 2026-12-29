"""2027 vai ser meu ano, carrossel de 09/01/2027, em kifer.saude/2027-01/meu-ano. Enviado para a aprovação final.
Tudo em SVG 2D liso, com personagem original desenhada em código, sem imagem de IA e sem foto.
Ideia: a promessa de janeiro contra a realidade de dezembro. O rosto da capa é partido no meio.
O que observar: humor que a pessoa reconhece, uma cena por promessa, a mesa que atravessa do 3 para o 4,
o cartão do último mês que entra no 6 e termina no convite. Não copie a estrutura em outro tema."""
import os, random, re
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
W,H,N,A=1080,1350,6,92
TE='#872d13';TL='#b04a24';VI='#5b2110';SD='#e6d2ba';CR='#f2ebe3';DD='#2e1a11';D2='#43271a';GO='#e9c27a';G2='#f0d094';G3='#d9ab5e';TX='#4a2a1e';OF='#fbf6ef';CO='#c98a63';PE='#e5b592'
R=random.Random(27)
from kit import _desenho as _d
_desenho=lambda n: _d(n,'fill')
# ---------- básicos
def box(x,y,t,st): return f'<div class="a" style="left:{x}px;top:{y}px;{st}">{t}</div>'
def tx(x,y,t,w,s,c,f=800,al='left',lh=1.07,ls='.006em'): return box(x,y,t,f'width:{w}px;font:{f} {s}px/{lh} Sora;letter-spacing:{ls};text-align:{al};color:{c}')
def pp(x,y,t,w,s,c,f=400,lh=1.42,al='left'): return box(x,y,t,f'width:{w}px;font:{f} {s}px/{lh} Poppins;color:{c};text-align:{al}')
def mao(x,y,t,s,c,r=-4,al='left',w=600): return box(x,y,t,f'width:{w}px;font:{s}px/1.05 Hand;color:{c};text-align:{al};transform:rotate({r}deg)')
def tag(x,y,t,bg,c,al='left'):
    d=f'<span style="display:inline-block;background:{bg};color:{c};font:700 27px/1 Sora;letter-spacing:.13em;padding:16px 24px 15px;border-radius:14px">{t}</span>'
    return box(x,y,d,'white-space:nowrap')
def svg(c): return f'<svg class="a" style="left:0;top:0" width="{N*W}" height="{H}" viewBox="0 0 {N*W} {H}">{c}</svg>'
def g(c,tr='',ex=''): return f'<g transform="{tr}" {ex}>{c}</g>'
def rr(x,y,w,h,r,c,ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {ex}/>'
def ci(x,y,r,c,ex=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {ex}/>'
def el(x,y,a,b,c,ex=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {ex}/>'
def pa(d,c='none',s=None,e=0,ex=''): return f'<path d="{d}" fill="{c}"'+(f' stroke="{s}" stroke-width="{e}" stroke-linecap="round" stroke-linejoin="round"' if s else '')+f' {ex}/>'
def icn(n,x,y,s,c): return f'<g transform="translate({x} {y}) scale({s/256})"><path fill="{c}" d="{_desenho(n)}"/></g>'
def logo(x,y,w,c): return box(x,y,ks(w,c),'')
def num(i,c): return box(X(i),88,f'{i:02d} / {N:02d}',f'width:{W-60}px;text-align:right;font:600 23px Sora;letter-spacing:.1em;color:{c}')
def estrela(cx,cy,R1,R2,rot=-90,n=5):
    P=[]
    for k in range(2*n):
        t=math.radians(rot+k*180/n); r=R1 if k%2==0 else R2; P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
CLIP=[]
def clip(x,y,w,h,c):
    k=f'c{len(CLIP)}'; CLIP.append(f'<clipPath id="{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'); return f'<g clip-path="url(#{k})">{c}</g>'
# ---------- personagem original. centro do rosto em 0,0
SK='#cf9068'; SE='#b87650'; HA=DD; HL='#57331f'
def cabelo(bagunca):
    o=''; P=[]
    if not bagunca:
        for k in range(15):
            t=math.radians(180+30-k*(240/14)); P.append((math.cos(t)*268,-70-math.sin(t)*248,96))
    else:
        q=random.Random(5)
        for k in range(15):
            t=math.radians(180+30-k*(240/14)); d=q.uniform(-14,46); P.append((math.cos(t)*(268+d),-70-math.sin(t)*(236+d),q.uniform(70,104)))
    o+=el(0,-60,275,255,HA)+''.join(ci(x,y,r,HA) for x,y,r in P)
    for x,y,r in P: # cachinho, traço grosso e chapado
        a=r*.5; o+=pa(f'M{x-a:.0f} {y:.0f} a{a:.0f} {a:.0f} 0 1 1 {a:.0f} {a:.0f}',s=HL,e=11)
    if bagunca:
        for d in ('M250 -300 q60 -60 92 -8 q14 42 -34 34','M330 -120 q78 -20 74 40 q-16 40 -50 12','M120 -350 q10 -80 66 -58 q34 30 -10 52','M300 60 q70 10 52 62 q-30 24 -48 -8'): o+=pa(d,s=HA,e=17)
    return o
def corpo(c,gola): # ombros
    return pa('M-400 700 L-400 580 Q-392 430 -250 400 L-90 356 L90 356 L250 400 Q392 430 400 560 L400 700Z',c)+pa('M-128 352 Q0 470 128 352 L104 330 L-104 330Z',gola)
def pescoco(c): return pa('M-86 200 L-86 356 Q0 440 86 356 L86 200Z',c)
def rosto(c,s): return ci(-222,20,44,c)+ci(222,20,44,c)+pa('M-216 -60 Q-216 -220 0 -220 Q216 -220 216 -60 L216 40 Q200 262 0 270 Q-200 262 -216 40Z',c)
def franja(c): return pa('M-222 -20 Q-236 -236 0 -250 Q236 -236 222 -20 Q196 -120 110 -132 Q40 -120 0 -160 Q-40 -120 -110 -132 Q-196 -120 -222 -20Z',c)
def oculos(cx,num=None,l=True):
    return pa(estrela(cx,-18,104,59),OF,OF,30)+pa(estrela(cx,-18,84,46),DD,DD,12)+pa(f'M{cx-32} 0 L{cx-2} -48',s='#fff',e=12)+pa(f'M{cx-4} 10 L{cx+17} -24',s='#fff',e=9)
def feliz(inteiro=True):
    o=cabelo(False)+pescoco(SE)+rosto(SK,SE)+franja(HA)
    o+=ci(-242,104,28,'none',f'stroke="{OF}" stroke-width="12"')+ci(242,104,28,'none',f'stroke="{OF}" stroke-width="12"')
    o+=el(-142,122,40,23,'#dd7d55')+el(142,122,40,23,'#dd7d55')
    o+=rr(-40,-36,80,16,8,OF)+oculos(-120)+(oculos(120) if inteiro else '')
    o+=pa('M-28 78 Q0 96 28 78',s=SE,e=13)
    o+=pa('M-116 134 Q0 158 116 134 Q100 236 0 238 Q-100 236 -116 134Z',DD)+pa('M-104 139 Q0 160 104 139 L98 164 Q0 186 -98 164Z',OF)
    return o
def acabado():
    o=cabelo(True)+pescoco('#a4663f')+rosto('#bf8159',SE)+franja(HA)
    o+=ci(222,96,30,'none','stroke="none"')
    # sobrancelha caída, olho pesado, olheiras
    o+=pa('M52 -104 Q110 -118 170 -76',s=DD,e=20)
    o+=el(108,-14,62,46,OF)+ci(104,6,23,DD)
    o+=pa('M40 -14 Q44 -68 108 -68 Q172 -68 176 -14 Q108 2 40 -14Z','#a4663f')+pa('M42 -13 Q108 4 174 -13',s=DD,e=12)
    o+=pa('M58 48 Q108 82 162 44',s='#8a4f2e',e=13)+pa('M74 78 Q110 100 146 76',s='#8a4f2e',e=10)
    o+=pa('M0 86 Q16 88 28 78',s='#a4663f',e=13)
    # boca torta com termômetro
    o+=g(rr(0,-19,184,38,19,OF)+rr(20,-7,130,14,7,SD)+rr(20,-7,100,14,7,TL)+''.join(rr(56+k*28,-19,6,14,2,DD) for k in range(3)),'translate(70 186) rotate(18)')
    o+=pa('M0 190 Q46 158 98 180',s=DD,e=17)
    # curativo
    o+=g(rr(-62,-25,124,50,25,GO)+rr(-24,-25,48,50,0,G2)+''.join(ci(a,b,4,G3) for a in(-10,10) for b in(-9,9)),'translate(142 -146) rotate(28)')
    return o
def lapis(): return g(rr(0,-13,170,26,4,GO)+rr(-34,-13,36,26,6,CO)+pa('M170 -13 L212 0 L170 13Z',OF)+pa('M196 -5 L212 0 L196 5Z',DD),'translate(196 -238) rotate(-42)')
# ---------- 1 capa
def capa():
    cx,cy=540,752; o=rr(0,0,540,H,0,GO)+rr(540,0,540,H,0,TE)
    raios=''.join(pa(f'M540 700 L{540+1500*math.cos(math.radians(a)):.0f} {700+1500*math.sin(math.radians(a)):.0f} L{540+1500*math.cos(math.radians(a+9)):.0f} {700+1500*math.sin(math.radians(a+9)):.0f}Z',G2) for a in range(92,270,18))
    o+=clip(0,0,540,H,raios)
    def folha(x,y,r,s=1,c='#752410',l='#93391c'): return g(rr(-70,-92,140,184,12,c)+rr(-48,-66,60,14,7,l)+''.join(rr(-48,-34+k*28,96 if k<3 else 52,10,5,l) for k in range(4)),f'translate({x} {y}) rotate({r}) scale({s})')
    o+=clip(540,0,540,H,folha(640,410,-16,.9)+folha(975,640,14,.95)+folha(980,300,-12,.95)+folha(700,90,20,1)+folha(972,62,30,.72))
    # confete só em janeiro
    q=random.Random(9)
    for x,y in ((60,300),(118,480),(56,640),(160,404),(96,770),(196,470),(40,892),(64,150),(56,64)):
        c=q.choice((TE,OF,TL,TE)); a=q.randint(0,90); o+=g(rr(-9,-20,18,40,5,c) if q.random()<.6 else ci(0,0,13,c),f'translate({x} {y}) rotate({a})')
    e=corpo(TE,OF)+feliz(False); d=corpo(VI,'#43180b')+acabado()+lapis()
    o+=clip(0,0,540,H,g(e,f'translate({cx} {cy}) scale(.93)'))+clip(540,0,700,H,g(d,f'translate({cx} {cy}) scale(.93)'))
    # bateria no fim
    o+=g(rr(0,0,118,62,16,'none',f'stroke="{CO}" stroke-width="9"')+rr(127,18,12,26,6,CO)+rr(14,14,14,34,5,GO),'translate(886 860) rotate(8)')
    def lin(t,lado,y,c): return box(0 if lado<0 else 562,y,t,f'width:{520 if lado<0 else 600}px;text-align:{"right" if lado<0 else "left"};font:800 136px/1 Sora;letter-spacing:-.012em;color:{c};white-space:nowrap')
    h=lin('2027',-1,72,DD)+lin('vai ser',1,72,OF)+lin('meu',-1,206,DD)+lin('ano.',1,206,OF)
    h+=mao(66,990,'eu em<br>janeiro',58,TE,-7,'left',280)+mao(772,1006,'eu em<br>dezembro',50,GO,4,'left',300)
    h+=tx(140,1194,'E dessa vez começa pelo<br><span style="color:'+GO+'">plano de saúde.</span>',800,54,OF,700,'center',1.16,'-.012em')
    return o,h
# ---------- 2 academia: a barra virou varal
def academia():
    x=X(2); y=640; o=rr(x,0,W,y,0,CR)+rr(x,y,W,H-y,0,TE)
    o+=''.join(icn('barbell',x+a,b,270 if a>99 else 210,'#e9dfd2') for a,b in ((720,340),))
    o+=clip(x,y,W,H-y,g(''.join(pa(f'M{k*150-300} 760 L{k*150+300} -40',s='#8f3216',e=34) for k in range(9)),f'translate({x} {y})'))
    ba=rr(x+70,y-13,1160,26,13,DD)
    def disco(px,h,c): return rr(px,y-h/2,46,h,18,c)
    ba+=disco(x+150,250,DD)+disco(x+100,170,TL)+rr(x+W,y-13,148,26,13,CO)+rr(x+W,y-13,30,26,0,CO)+disco(x+W+24,250,GO)+disco(x+W+78,170,TL)
    # camiseta
    ro=pa(f'M{x+276} {y+30} l70 -34 q46 40 92 0 l70 34 l54 96 l-62 34 l-24 -34 l0 196 l-168 0 l0 -196 l-24 34 l-62 -34Z',GO)+pa(f'M{x+346} {y-4} q46 40 92 0 l-12 -10 l-68 0Z',G3)
    # toalha
    ro+=rr(x+590,y-22,170,330,14,OF)+rr(x+590,y+214,170,22,0,CO)+rr(x+590,y+250,170,12,0,CO)
    # meia
    ro+=pa(f'M{x+820} {y-18} l96 0 l0 176 q0 26 24 38 l44 24 q34 22 14 56 q-20 30 -60 14 l-96 -44 q-24 -12 -24 -44Z',PE)+rr(x+814,y-22,108,48,12,TL)
    global VARAL; VARAL=ba+ro
    # teia e aranha
    h=num(2,TE)+tag(x+A,150,'JANEIRO',TE,OF)+tx(x+A,246,'Vou treinar 5 vezes<br>por semana.',930,82,DD)
    h+=tag(x+A,1012,'DEZEMBRO',GO,DD)+tx(x+A,1094,'Treinei 5 vezes.',940,106,OF)+mao(x+A+420,1232,'no ano inteiro',72,GO,-3)
    return o,h
# ---------- 3 inglês
MESA=1130
def mesa(): # atravessa do 3 para o 4
    o=''
    for i,(a,b) in ((3,(TL,TE)),(4,(TE,VI))): pass
    o=rr(X(3)+0,MESA,W*2,34,0,VI)+rr(X(3),MESA+34,W*2,H-MESA-34,0,TE)
    for a in (-500,240,980,1720):
        o+=clip(X(3),0,W*2,H,rr(X(3)+a,MESA+66,680,220,18,'#94371a')+rr(X(3)+a+270,MESA+106,140,24,12,GO))
    return o
def ingles():
    x=X(3); o=rr(x,0,W,H,0,DD)
    o+=clip(x,0,W,MESA,''.join(ci(x+880,1040,r,c) for r,c in ((700,'#38211a' if 0 else '#352015'),(520,'#3d2619'),(340,'#472d1e'))))
    # balões
    o+=rr(x+A,140,800,300,44,CR)+pa(f'M{x+300} 430 l0 66 l84 -66Z',CR)
    o+=rr(x+236,532,770,388,44,GO)+pa(f'M{x+776} 910 l62 68 l28 -68Z',GO)
    # livro aberto? não, fechado e deitado, sem uso
    L=x+470; o+=rr(L,MESA-64,470,64,12,TL)+rr(L+26,MESA-52,418,40,6,OF)+''.join(rr(L+40,MESA-43+k*12,404,4,2,SD) for k in range(3))+rr(L,MESA-64,470,14,7,TL)+rr(L,MESA-14,470,14,7,TL)+rr(L,MESA-64,40,64,12,TL)
    L2=L+40; o+=rr(L2,MESA-120,400,56,12,CO)+rr(L2+22,MESA-109,330,34,6,OF)+rr(L2+330,MESA-120,70,56,12,CO)+rr(L2,MESA-120,400,12,6,CO)+rr(L2,MESA-76,400,12,6,CO)
    h=num(3,GO)+tag(x+A+44,180,'JANEIRO',TE,OF)+tx(x+A+44,262,'Esse ano eu fico<br>fluente em inglês.',740,68,DD)
    h+=tag(x+282,576,'DEZEMBRO',DD,GO)+tx(x+282,658,'The book is<br>on the table.',700,98,TE)
    return o,h
# ---------- 4 água
def agua():
    x=X(4); o=rr(x,0,W,H,0,GO)
    o+=rr(x+540,0,540,MESA,0,G2)
    o+=''.join(icn('drop',x+a,b,s,G2) for a,b,s in ((24,560,180),(392,488,120)))+''.join(icn('coffee-bean',x+a,b,s,GO) for a,b,s in ((890,530,160),))
    # garrafa
    gx,gy=x+150,600
    o+=rr(gx+72,gy-66,116,84,16,TE)+pa(f'M{gx+84} {gy+10} l92 0 l0 44 q0 26 44 52 q40 26 40 72 l0 {MESA-gy-178-30} q0 30 -30 30 l-200 0 q-30 0 -30 -30 l0 -{MESA-gy-178-30} q0 -46 40 -72 q44 -26 44 -52Z',OF)
    o+=pa(f'M{gx+20} {gy+210} q55 -26 110 0 t110 0 l0 {MESA-gy-210-46} q0 26 -26 26 l-168 0 q-26 0 -26 -26Z',PE)
    o+=rr(gx+20,gy+290,220,132,0,TE)+icn('drop',gx+84,gy+310,92,OF)
    # caneca gigante
    cx,cy=x+600,760; o+=pa(f'M{cx+306} {cy+66} q118 -12 118 100 q0 118 -126 118',s=TE,e=44)
    o+=pa(f'M{cx} {cy} l330 0 l0 {MESA-cy-60} q0 60 -60 60 l-210 0 q-60 0 -60 -60Z',TE)+el(cx+165,cy,165,34,VI)+el(cx+165,cy+4,140,23,DD)
    # carinha da caneca
    o+=pa(f'M{cx+78} {cy+170} q26 20 52 0',s=OF,e=13)+pa(f'M{cx+198} {cy+170} q26 20 52 0',s=OF,e=13)+pa(f'M{cx+138} {cy+226} q26 -20 52 0',s=OF,e=13)
    for k,a in enumerate((80,160,240)): o+=pa(f'M{cx+a} {cy-64} q-28 -36 0 -72 q28 -36 0 -72',s=OF,e=17)
    h=num(4,TE)+tag(x+A,150,'JANEIRO',TE,OF)+tx(x+A,236,'2 litros<br>de água<br>por dia.',420,72,DD)
    h+=tag(x+590,150,'DEZEMBRO',DD,GO)+tx(x+590,236,'Café<br>conta?',480,112,TE)
    return o,h
# ---------- 5 o plano adiado
def plano():
    x=X(5); o=rr(x,0,W,H,0,CR)
    hb=lambda c:g(icn('heartbeat',0,0,1150,c),f'translate({x+196} 380) rotate(-12)')
    global CORACAO; CORACAO=clip(X(6),0,W,H,hb('#92361a'))
    o+=clip(x,0,W,H,hb('#eadfd1'))
    L=[('JAN','Esse ano eu faço.',0,OF,DD,TE,OF),('FEV','Depois do Carnaval.',56,OF,DD,TE,OF),('JUL','Mês que vem eu vejo.',112,OF,DD,TE,OF),('OUT','Deixa passar o Natal.',168,OF,DD,TE,OF)]
    L=[('JAN','Esse ano eu faço.',0,OF,DD,VI,OF),('FEV','Depois do Carnaval.',46,SD,DD,TL,OF),('JUL','Mês que vem eu vejo.',92,GO,DD,TE,OF),('NOV','Agora só em janeiro.',138,TL,OF,VI,OF)]
    h=num(5,TE)+tx(x+A,150,'E o plano de saúde?',900,60,TE,400)+tx(x+A,226,'Adiado o ano<br>inteiro.',940,118,DD)
    y=540
    for m,t,d,bg,c,b2,c2 in L:
        o+=rr(x+A+d,y,770,126,30,bg)+rr(x+A+d+22,y+22,124,82,20,b2)
        h+=box(x+A+d+22,y+22,m,f'width:124px;text-align:center;font:800 32px/82px Sora;letter-spacing:.04em;color:{c2}')+box(x+A+d+176,y,t,f'width:600px;font:600 44px/126px Poppins;letter-spacing:-.02em;color:{c};white-space:nowrap')
        y+=146
    o+=rr(x+A+184,y,W+58-A-184,150,30,DD)+rr(x+A+206,y+25,140,100,20,GO)
    h+=box(x+A+206,y+25,'DEZ',f'width:140px;text-align:center;font:800 36px/100px Sora;letter-spacing:.04em;color:{DD}')+box(x+A+376,y,'2027 vai ser meu ano.',f'width:600px;font:700 41px/150px Sora;letter-spacing:-.012em;color:{OF};white-space:nowrap')
    # seta no slide 6
    o+=pa(f'M{x+950} {y+44} l34 31 l-34 31',s=GO,e=14)
    return o,h
# ---------- 6 fecho
def fecho():
    x=X(6); o=rr(x,0,W,H,0,TE)
    o+=clip(x,0,W,H,''.join(pa(f'M{x+800} 1130 L{x+800+1700*math.cos(math.radians(a)):.0f} {1130+1700*math.sin(math.radians(a)):.0f} L{x+800+1700*math.cos(math.radians(a+9)):.0f} {1130+1700*math.sin(math.radians(a+9)):.0f}Z','#92361a') for a in range(150,400,18)))*0
    o+='@@'
    h=num(6,GO)+tx(x+A,166,'Em 2027,<br>comece por ele.',960,104,OF)
    h+=pp(x+A,428,'Manda as idades, a cidade e se tem CNPJ.<br>A gente compara os planos para você.',930,38,CR)
    o+=rr(x+A,574,896,164,30,OF)+ci(x+A+83,656,49,'#25a75a')
    h+=box(x+A+54,627,zap(58),'')+box(x+A+164,610,f'Chama a Kifer no WhatsApp<br><span style="font-weight:400;color:{TX}">pelo link da bio.</span>',f'font:600 35px/1.35 Poppins;color:{DD};white-space:nowrap')
    # personagem inteira, feliz
    o+=clip(x,740,W,H-740,g(corpo(GO,OF)+feliz(),f'translate({x+800} 1058) scale(.68)'))
    return o,h
def lista():
    x=X(6); y=800; o=g(rr(0,0,430,400,30,OF),f'translate({x+A} {y})'); h=''
    for k,(t,m) in enumerate((('Plano de saúde',1),('Academia',0),('Inglês',0),('Água',0))):
        b=y+34+k*86
        o+=rr(x+A+30,b,56,56,14,TE if m else 'none',f'stroke="{TE if m else CO}" stroke-width="6"')
        if m: o+=pa(f'M{x+A+44} {b+29} l11 12 l20 -24',s=OF,e=9)
        h+=box(x+A+108,b,t,f'font:{700 if m else 500} {35 if m else 35}px/58px Poppins;letter-spacing:-.02em;color:{TE if m else TX};white-space:nowrap')
    return o,h
def main():
    S='';T=''
    P=[capa(),academia(),ingles(),agua(),plano(),fecho(),lista()]
    fundo=P[5][0]+P[6][0]
    f6,c6=P[5][0].split('@@')
    S=P[1][0]+P[2][0]+VARAL+P[3][0]+P[0][0]+mesa_frente()+f6+CORACAO+P[4][0]+c6+P[6][0]
    # plano entra depois do fundo do 6 por causa do cartão que atravessa
    T=''.join(q[1] for q in P)
    body=svg(f'<defs>{"".join(CLIP)}</defs>'+S)+T+logo(X(6)+A,1238,64,GO)+box(X(6)+A+80,1240,'Kifer Saúde',f'font:600 30px/50px Sora;letter-spacing:-.02em;color:{OF}')
    render(__file__,body,N)
def mesa_frente(): return mesa()
main()
