"""Carrossel de 12/05/2027, Dia Internacional da Enfermagem. Uma premiação com os troféus que a enfermagem merece. O confete passa do 1 para o 2 e a faixa passa do 4 para o 5."""
import sys, pathlib, random
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,TE)+chao(2,PS)+chao(3,DD)+chao(4,GO)+chao(5,CR)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def curativo(c=PS,c2=OF,p=CO): return rt(-190,-52,380,104,52,c)+rt(-66,-52,132,104,0,c2)+''.join(ci(a,b,6,p) for a in (-150,-118,-86,86,118,150) for b in (-20,18))+''.join(ci(a,b,5,'#d9c4ae') for a in(-36,-12,12,36) for b in(-26,0,26))
def base(w=420,c=DD,c2=EB,t='',ct=GO): return rt(-w/2+40,0,w-80,46,8,c2)+rt(-w/2,46,w,150,12,c)+(rt(-w/2+34,78,w-68,86,8,ct)+tx(0,132,t,32,DD,700,ls='-.02em') if t else '')
def estrela(r,c): return poli([(r*(1 if k%2==0 else .45)*math.sin(k*math.pi/5),-r*(1 if k%2==0 else .45)*math.cos(k*math.pi/5)) for k in range(10)],c)
# ------------------------------------------------ 1 o troféu
taca=tr('M-196 -250C-330 -262 -330 -70 -150 -54',GO,40)+tr('M196 -250C330 -262 330 -70 150 -54',GO,40)
taca+=pa('M-214 -320L214 -320C214 -120 150 20 40 44L40 120L96 150L96 172L-96 172L-96 150L-40 120L-40 44C-150 20 -214 -120 -214 -320Z',GO)
taca+=pa('M120 -320L214 -320C214 -120 150 20 40 44L40 120L96 150L96 172L30 172C10 100 118 -20 120 -320Z','#d7ab5c')+rt(-236,-348,472,46,14,OF)
taca+=em(curativo(),0,-150,-18)
o+=box(A,92,tit('Para quem achou',OF,76,300,1.05,'-.04em')+tit('a veia<br>de primeira',GO,150,800,.95,'-.05em'),'width:930px')
random.seed(5); conf=''
for k in range(80):
    x=random.randint(30,1500); y=random.randint(470,1240)
    if 200<x<880 and y>520: continue
    if x>1080 and (y>470): x=1080+random.randint(-120,150)
    if x<1160 and y<530 and x<960: continue
    if x>1060 and y>1060: continue
    c=random.choice((GO,CL,PS,OF) if x<1060 else (GO,CL,TE)); r=random.randint(0,180)
    conf+=em(rt(-15,-8,30,16,3,c) if k%3 else ci(0,0,11,c),x,y,r)
o+=clip(1,g_(ci(540,900,430,'#7a2610')))+g_(conf)+clip(1,g_(em(taca,540,920,0,1.0)+em(base(560,DD,EB,'12/05, Enfermagem'),540,1090)))
def cab(i,ey,t,ce,ct,cn,s=100): return olho(X(i)+A,98,ey,ce)+pg(i,N,cn)+box(X(i)+A,146,tit(t,ct,s,800,1.0,'-.04em'),'width:930px')
def leg(i,t,c,y=1160,w=896): return box(X(i)+A,y,f'<div style="font:500 38px/1.42 Poppins;color:{c}">{t}</div>',f'width:{w}px')
# ------------------------------------------------ 2 seringa de ouro
g=X(2)
o+=cab(2,'TROFÉU SERINGA DE OURO','“É só uma<br>picadinha”',TE,DD,TE,108)
ser=rt(-9,-330,18,150,6,CO)+rt(-30,-196,60,50,8,TE)+rt(-78,-150,156,400,22,OF)+rt(-58,-20,116,250,12,CL)+''.join(rt(18,-110+k*46,44 if k%2==0 else 28,8,4,DD) for k in range(8))+rt(-112,250,224,30,12,TE)+rt(-14,-40,28,20,0,TE)+rt(-58,-44,116,26,6,DD)
lou=''
for l in(-1,1):
    for k in range(7):
        a=math.radians(205-k*26) ; x=l*(math.sin(math.radians(20+k*21))*250); y=150-math.cos(math.radians(180-(20+k*21)))*-1*250
        lou+=em(f'<ellipse rx="46" ry="19" fill="{TE if k%2 else RU}"/>',x,60+math.cos(math.radians(20+k*21))*250,l*(70-k*21+20))
lou=tr('M-60 296A250 250 0 0 1 -100 -170M60 296A250 250 0 0 0 100 -170',TE,7)+lou
o+=clip(2,g_(ci(g+540,770,300,GO)+em(lou,g+540,720)+em(ser,g+540,720,0,.92)+em(base(420,DD,EB),g+540,966,0,.9)+tx(g+540,1084,'1º lugar',44,GO,700)))
o+=leg(2,'Falou com tanta calma que deu<br>até para acreditar.',DD,1184)
# ------------------------------------------------ 3 medalha do plantao
g=X(3)
o+=clip(3,g_(rt(g+640,-10,96,660,0,CL)+rt(g+736,-10,96,660,0,RU)))
med=ci(0,0,262,GO)+''.join(em(ci(0,-262,26,GO),0,0,k*18) for k in range(20))+ci(0,0,212,OF)
for k in range(12): med+=em(rt(-6,-196,12,34 if k%3==0 else 20,4,TE),0,0,k*30)
med+=tr('M0 0L0 -128',DD,20)+tr('M0 0L92 54',TE,20)+ci(0,0,22,DD)+tx(0,116,'12h',58,TE,800)
o+=clip(3,g_(em(rt(-116,-30,232,60,16,'#d7ab5c'),g+736,560)+em(med,g+736,846,0,1.0)))
xic=rt(-62,-50,124,112,22,PS)+tr('M62 -22C112 -26 112 40 60 34',PS,18)+rt(-90,62,180,18,9,CO)+rt(-62,-50,124,22,10,TE)
o+=clip(3,g_(em(xic,g+232,1010,0,1.45)))
o+=olho(g+A,98,'MEDALHA PLANTÃO',GO)+pg(3,N,GO)
o+=box(g+A,146,tit('Café frio,<br>pé cansado',OF,92,800,1.0,'-.04em'),f'width:930px;')
o+=leg(3,'E ainda deu bom dia para o corredor inteiro.',PS,1200)
# ------------------------------------------------ 4 faixa da campainha
g=X(4)
o+=cab(4,'FAIXA OUVIDO ABSOLUTO','Ouviu a campainha<br>antes de tocar',TE,DD,TE,88)
sino=rt(-14,-226,28,44,10,DD)+pa('M-150 110C-120 70 -124 0 -116 -60C-106 -150 -60 -186 0 -186C60 -186 106 -150 116 -60C124 0 120 70 150 110Z',TE)+pa('M60 -170C96 -146 110 -110 116 -60C124 0 120 70 150 110L70 110C84 20 92 -80 60 -170Z','#6f2410')+rt(-176,104,352,40,20,DD)+ci(0,166,36,CL)
ond=''.join(tr(f'M{l*(210+k*56)} {-120-k*26}C{l*(262+k*62)} {-50-k*6} {l*(262+k*62)} {30+k*6} {l*(210+k*56)} {90+k*26}',TE,16) for l in(-1,1) for k in(0,1))
o+=clip(4,g_(ci(g+540,700,330,'#dfb467')+em(ond+sino,g+540,690,0,1.08)))
# faixa diagonal que entra no 5
o+=g_(poli([(g+56,1089),(g+1330,800),(g+1330,930),(g+56,1219),(g+100,1144)],TE)+poli([(g+63,1100),(g+1330,812),(g+1330,820),(g+68,1108)],GO)+poli([(g+68,1198),(g+1330,910),(g+1330,918),(g+63,1206)],GO)+poli([(g+1330,800),(g+1390,786),(g+1356,858),(g+1390,916),(g+1330,930)],'#6f2410')+gt(tx(0,0,'três da manhã, já na porta',50,OF,700,'middle','-.02em'),f'translate({g+560} 1064) rotate(-12.75)'))
o+=leg(4,'A gente nem chamou de novo.',DD,1246,896)
# ------------------------------------------------ 5 diploma
g=X(5)
o+=cab(5,'DIPLOMA DE TRADUÇÃO','Fala médico<br>fluente',TE,DD,TE,108)
d=rt(0,0,820,560,14,OF)+f'<rect x="24" y="24" width="772" height="512" rx="8" fill="none" stroke="{GO}" stroke-width="10"/><rect x="44" y="44" width="732" height="472" rx="4" fill="none" stroke="{CO}" stroke-width="3"/>'
d+=ptx(410,112,'onde se lê',34,CO,500,'middle')
d+=tr('M196 184C206 146 222 146 220 182C218 214 236 200 246 172C254 152 266 158 262 186C260 206 282 200 292 178C300 160 316 164 310 184C306 200 330 200 352 176C372 154 380 170 372 186C366 200 392 192 412 182C440 168 456 170 470 184C486 198 508 170 520 160C540 144 548 172 538 190C532 204 560 196 590 178C610 168 622 172 640 180',DD,8)
d+=ptx(410,286,'leia-se',34,CO,500,'middle')+tx(410,356,'1 comprimido',62,TE,800,ls='-.045em')+tx(410,420,'a cada 8 horas',62,TE,800,ls='-.045em')
d+=ptx(120,488,'com paciência e duas explicações',27,TX,400)
o+=clip(5,g_(em(d,g+168,420,3)))
selo=''.join(em(ci(0,-86,24,RU),0,0,k*24) for k in range(15))+ci(0,0,92,RU)+em(estrela(56,GO),0,2)
o+=clip(5,g_(em(poli([(-46,60),(-10,60),(-26,190),(-54,164),(-82,182)],TE)+poli([(46,60),(10,60),(26,190),(54,164),(82,182)],TE)+selo,g+880,1010)))
o+=leg(5,'Enfermeiro, técnico e auxiliar.<br>São <b style="color:'+TE+'">quase 3 milhões</b> no Brasil.',DD,1130,680)
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'E O PRÊMIO VAI PARA',GO)
o+=box(g+A,250,tit('Marca quem já<br>cuidou de você',OF,102,800,1.06,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">E escolhe o troféu dessa pessoa.<br>A semana é da enfermagem, até 20/05.</div>'+zp(mt=46,t='Obrigado por cuidar da gente',s='Equipe Kifer Saúde, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
