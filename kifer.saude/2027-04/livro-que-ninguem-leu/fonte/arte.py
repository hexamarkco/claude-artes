"""Carrossel de 23/04/2027, Dia Mundial do Livro. O contrato do plano vira um livro de suspense, escrito por Letra Miúda.
Cada slide é um capítulo com a sua cena. O rolo de letra miúda sai do livro e vira a rua do capítulo 1, a luz da porta entra no 3 e o barbante leva ao 4."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
NT='#3d261a'   # noite um tom acima do marrom
o=chao(1,RU)+chao(2,DD)+chao(3,TE)+chao(4,SD)+chao(5,GO)+chao(6,TE)

def miudo(x,y,w,n,c,dy=17,h_=5,semente=3):
    """linhas de letra miúda"""
    r=''
    for k in range(n):
        q=(k*37+semente*11)%23
        a=x; fim=x+w-(q*w/60 if k%4==3 else 0); j=0
        while a<fim-8:
            l=min(22+((k*5+j*7+semente)%5)*13,fim-a); r+=rt(a,y+k*dy,l,h_,h_/2,c); a+=l+9; j+=1
    return r
def det(x,y,s,casaco=CL,chapeu=TE,pele=CO,perna=EB,fita=GO,braco='livro'):
    """detetive de pé, com os pés em y"""
    q=rt(-50,300,38,92,8,perna)+rt(12,300,38,92,8,perna)+pa('M-84 392C-84 372 -60 366 -12 368L-12 392Z',perna)+pa('M84 392C84 372 60 366 12 368L12 392Z',perna)
    q+=rt(-30,-6,60,64,28,pele)
    q+=pa('M-60 66C-92 110 -94 230 -108 326C-60 344 60 344 108 326C94 230 92 110 60 66C40 52 -40 52 -60 66Z',casaco)
    q+=poli([(-62,72),(-34,22),(0,84)],chapeu)+poli([(62,72),(34,22),(0,84)],chapeu)
    q+=rt(-93,196,186,26,4,chapeu)+rt(-18,190,36,38,6,fita)
    q+=tr('M0 88L0 190M0 224L0 334',chapeu,5)
    q+=pa('M-50 -22C-54 -84 -34 -100 0 -88C34 -100 54 -84 50 -22Z',chapeu)+rt(-51,-44,102,22,3,fita)
    q+=f'<ellipse cx="0" cy="-16" rx="94" ry="16" fill="{chapeu}"/>'
    if braco=='lupa':
        q+=tr('M-70 96C-112 130 -128 170 -134 214',casaco,44)+ci(-136,222,21,pele)+tr('M-136 222L-152 268',chapeu,16)+ci(-172,318,56,chapeu)+ci(-172,318,42,OF)+rt(-196,300,48,7,3,chapeu)+rt(-196,316,34,7,3,chapeu)+rt(-196,332,42,7,3,chapeu)
    if braco=='relogio': q+=tr('M70 96C112 140 104 170 30 164',casaco,44)+ci(26,164,20,pele)+ci(44,162,17,fita)+tr('M44 162L44 152M44 162L52 162',perna,4)
    return gt(q,f'translate({x} {y-392*s}) scale({s})')
def poste(x,y,h_,c,luz):
    return rt(x-9,y-h_,18,h_,4,c)+rt(x-34,y-20,68,20,6,c)+tr(f'M{x} {y-h_}C{x} {y-h_-60} {x+90} {y-h_-60} {x+90} {y-h_+6}',c,16)+pa(f'M{x+42} {y-h_+40}C{x+46} {y-h_-12} {x+134} {y-h_-12} {x+138} {y-h_+40}Z',c)+ci(x+90,y-h_+44,20,luz)

# ---------------------------------------------------------------- 1 a capa é o livro
BW,BH=742,1010
def livro():
    q=''
    # miolo e contracapa
    q+=rt(14,16,BW+58,BH,16,EB)
    q+=rt(20,30,BW+34,BH-34,6,OF)
    for k in range(5): q+=rt(BW+6+k*9,30,3,BH-34,0,SD)
    # capa
    q+=rt(0,0,BW,BH,16,DD)
    # cena, presa dentro da capa
    c=rt(56,0,BW-56,BH,0,DD)
    c+=poli([(244,482),(350,482),(760,872),(130,872)],NT)
    c+=poli([(56,872),(BW,872),(BW,1010),(56,1010)],'#24130b')+poli([(130,872),(760,872),(905,1010),(108,1010)],GO)
    c+=poste(206,898,452,TE,GO)
    # a sombra do detetive é feita de letra miúda
    c+=gt(miudo(-90,0,180,8,'#a7772f',15,6),'translate(520 924) skewX(-24)')
    c+=det(528,914,1.06,braco='lupa')
    q+=f'<clipPath id="cp"><rect width="{BW}" height="{BH}" rx="16"/></clipPath><g clip-path="url(#cp)">{c}</g>'
    q+=rt(0,0,56,BH,16,TE)+rt(40,0,16,BH,0,TE)+rt(56,0,5,BH,0,EB)
    # título do livro
    q+=tx(104,76,'LETRA MIÚDA',30,GO,700,'start','.2em')
    q+=tx(98,214,'Contrato',134,OF,800,'start','-.045em')
    q+=tx(102,298,'do plano de saúde',66,GO,800,'start','-.04em')
    q+=tx(104,360,'suspense em 48 páginas',30,PS,400,'start','0em')
    return q
# rolo de letra miúda, sai do miolo e vira a rua do slide 2
y0=1206
rolo=pa(f'M820 1120C900 1096 940 1130 960 1160C985 1200 1010 {y0} 1080 {y0}L1100 {y0}L1100 {y0+96}L1080 {y0+96}C960 {y0+96} 920 1250 890 1225C860 1200 850 1200 820 1210Z',OF)
o+=box(A,84,tit('O livro que ninguém<br>leu até o fim',OF,97,800,1.04,'-.045em'),'width:960px')
# marcador logo no começo do livro
o+=g_(rolo)
marc=pa('M0 0L92 0L92 250L46 206L0 250Z',CL)
o+=clip(1,g_(gt(gt(marc,'translate(560 -86)')+livro(),'translate(128 392) rotate(-4)')))

o+=mao('parei aqui',806,280,38,GO,-5)

# ---------------------------------------------------------------- 2 capítulo 1, a cidade é o gráfico
g=X(2)
def cab(i,cap,titulo,ce,ct,cn,s=112): return olho(X(i)+A,98,f'CAPÍTULO {cap}',ce)+pg(i,N,cn)+box(X(i)+A,148,tit(titulo,ct,s,800,1.0,'-.034em'),'width:960px')
ceu=ci(g+560,742,150,GO)+ci(g+510,706,22,'#d9ae62')+ci(g+600,800,34,'#d9ae62')+ci(g+616,676,14,'#d9ae62')
for a,b,r in((130,560,5),(250,640,4),(340,540,6),(980,520,5),(640,540,4),(90,760,4)): ceu+=ci(g+a,b,r,PS)
def predio(x,h_,w,c,num,un,txt,ctx,lit,topo=''):
    t=y0-h_; q=rt(x,t,w,h_,0,c)+rt(x-12,t-16,w+24,22,0,c)+topo
    q+=tx(x+w/2,t+112,num,100,ctx,800)+tx(x+w/2,t+156,un,36,ctx,700,ls='-.02em')
    for k,l in enumerate(txt): q+=f'<text x="{x+w/2}" y="{t+206+k*36}" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="29" fill="{ctx}">{l}</text>'
    yy=t+206+len(txt)*36+4; k=0
    while yy+46<y0-26:
        for j in range(4): q+=rt(x+30+j*(w-60-42)/3,yy,42,46,3,lit if (k*3+j*5)%4 in(0,3) else '#00000030')
        yy+=74; k+=1
    return q
fundo=''.join(rt(g+a,y0-b,w,b,0,NT) for a,b,w in((34,420,100),(330,520,120),(620,560,90),(940,480,104)))
o+=clip(2,g_(ceu+fundo+predio(g+92,286,270,CL,'24','horas',['urgência','e emergência'],EB,GO)+predio(g+396,428,270,RU,'180','dias',['quase todo','o resto'],OF,GO)+predio(g+700,612,288,TE,'300','dias',['parto'],OF,GO,rt(g+838,y0-612-90,10,80,3,TE)+ci(g+843,y0-706,12,CL))+det(g+226,y0-300,.62,GO,TE,CO,EB,CL,'relogio')))
o+=cab(2,1,'A longa espera',GO,OF,GO)
o+=box(g+A,284,p('É a carência, o tempo entre assinar<br>e poder usar. Estes são os prazos máximos,<br>e muita operadora pede menos.',PS,0,37,1.42),'width:880px')
fim=pa(f'M{g+1000} {y0}C{g+1064} {y0-6} {g+1064} {y0+102} {g+1000} {y0+96}Z',SD)+pa(f'M{g+1006} {y0+18}C{g+1044} {y0+20} {g+1044} {y0+78} {g+1008} {y0+76}C{g+1030} {y0+62} {g+1026} {y0+36} {g+1006} {y0+34}Z',CO)
o+=g_(rt(g-10,y0,1012,96,0,OF)+fim+miudo(g-60,y0+18,1030,4,'#c9b7a2',18,6))
o+=clip(1,g_(miudo(1022,y0+18,76,4,'#c9b7a2',18,6,3)))

# ---------------------------------------------------------------- 3 capítulo 2, a porta que abre todo ano
g=X(3)
luz=poli([(g+560,1010),(g+902,1010),(g+1290,1350),(g,1350)],GO)
o+=clip(3,g_(rt(g,1010,W,340,0,'#6f2410')+rt(g,996,W,16,0,'#6f2410')),1)
o+=clip(3,g_(luz),2)
porta=rt(g+528,452,406,560,0,EB)+rt(g+560,484,342,528,0,GO)
folha=poli([(g+902,484),(g+1010,440),(g+1010,1062),(g+902,1012)],RU)+poli([(g+922,520),(g+990,494),(g+990,720),(g+922,726)],'#9a3f1d')+poli([(g+922,768),(g+990,770),(g+990,1000),(g+922,968)],'#9a3f1d')+ci(g+984,752,0,GO)
vulto=tr(f'M{g+742} 734C{g+800} 760 {g+806} 830 {g+774} 862',DD,42)+det(g+694,1012,.98,DD,EB,EB,EB,EB)
bol=gt(rt(-62,-84,124,168,8,OF)+tx(0,-34,'R$',44,TE)+tr('M0 58L0 0M-26 26L0 -4L26 26',CL,13),f'translate({g+826} 842) rotate(9)')+ci(g+772,866,21,EB)
o+=clip(3,g_(porta+vulto+bol+folha+ci(g+926,752,12,GO)))
o+=cab(3,2,'Ele sempre volta',GO,OF,GO,106)
o+=box(g+A,300,p('É o reajuste. Ele aparece<br>todo ano, no aniversário<br>do contrato.',PS,0,40,1.42),'width:560px')
def fato(x,t,s,w): return box(x,1150,f'<div style="font:800 42px/1.1 Sora;letter-spacing:-.035em;color:{TE}">{t}</div><div style="font:500 32px/1.38 Poppins;color:{DD};margin-top:12px">{s}</div>',f'width:{w}px')
o+=fato(g+378,'No individual','a ANS põe um teto<br>no aumento.',350)+fato(g+728,'No coletivo','vale a regra que<br>está no contrato.',350)

# ---------------------------------------------------------------- 4 capítulo 3, o cartaz
g=X(4)
o+=cab(4,3,'O hospital que sumiu',TE,DD,TE,87)
cz=rt(0,0,640,670,6,OF)+rt(22,22,596,626,2,'none',f'stroke="{DD}" stroke-width="5"')
cz+=tx(320,118,'PROCURA-SE',76,TE,800,ls='-.03em')
cz+=rt(56,154,528,330,0,PS)
# prédio do hospital
cz+=rt(110,300,420,184,0,CL)+rt(208,206,224,278,0,RU)+rt(196,196,248,20,0,TE)+rt(98,290,112,16,0,TE)+rt(430,290,112,16,0,TE)
cz+=ci(320,268,42,OF)+rt(309,242,22,52,3,TE)+rt(294,257,52,22,3,TE)
for a in(132,172,452,492): cz+=rt(a,326,26,38,2,OF)+rt(a,388,26,38,2,OF)
for a in(236,378): cz+=rt(a,334,26,38,2,OF)
cz+=rt(284,392,72,92,4,DD)+rt(317,392,6,92,0,CL)
cz+=f'<text x="320" y="552" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="37" fill="{DD}">visto pela última vez</text><text x="320" y="604" text-anchor="middle" font-family="Poppins" font-weight="500" font-size="37" fill="{DD}">na rede do seu plano</text>'
o+=clip(4,g_(gt(cz,f'translate({g+226} 300) rotate(-3)')))
o+=box(g+A,1062,f'<div style="font:500 37px/1.42 Poppins;color:{DD}">Se um hospital sai da rede na sua cidade,<br>a operadora avisa <b style="color:{TE}">30 dias antes</b>.<br>Confira a lista <b style="color:{TE}">pelo nome do seu plano</b>.</div>','width:896px')
# barbante de investigação, do cartaz para a página do capítulo 4
fio=tr(f'M{g+850} 322C{g+980} 430 {g+1130} 440 {g+1236} 358',RU,8)

# ---------------------------------------------------------------- 5 capítulo 4, a máquina de escrever
g=X(5)
o+=cab(5,4,'A última página',TE,DD,TE,108)
mq=rt(g+120,322,840,590,4,OF)
o+=clip(5,g_(mq))
o+=box(g+184,392,f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.035em;color:{TE}">Plano individual</div><div style="font:500 36px/1.42 Poppins;color:{DD};margin-top:12px">A operadora só encerra por fraude<br>ou falta de pagamento.</div><div style="width:712px;height:4px;background:{SD};margin:34px 0"></div><div style="font:800 46px/1.1 Sora;letter-spacing:-.035em;color:{TE}">Plano coletivo</div><div style="font:500 36px/1.42 Poppins;color:{DD};margin-top:12px">O final está no contrato. Procure<br>o prazo de aviso e a multa.</div>','width:712px')
m=rt(g+28,900,70,54,12,RU)+rt(g+982,900,70,54,12,RU)+rt(g+74,884,932,86,43,DD)+rt(g+150,908,780,12,6,NT)
m+=pa(f'M{g+130} 960L{g+950} 960L{g+1010} 1360L{g+70} 1360Z',TE)+pa(f'M{g+170} 990L{g+910} 990L{g+922} 1064L{g+158} 1064Z',DD)
m+=ci(g+260,1027,20,GO)+ci(g+820,1027,20,GO)+rt(g+300,1022,480,10,5,NT)
for r,(n,yy,le) in enumerate(((10,1118,162),(10,1190,146),(10,1262,130))):
    pass_=(1080-2*le)/(n-1)
    for k in range(n): m+=ci(g+le+k*pass_,yy,29,EB)+ci(g+le+k*pass_,yy-5,27,OF if (r,k) not in((0,7),(1,3),(2,6)) else CL)
let=('QWERTYUIOP','ASDFGHJKLÇ','ZXCVBNM,.?')
for r,(yy,le) in enumerate(((1118,162),(1190,146),(1262,130))):
    for k,ch in enumerate(let[r]): m+=tx(g+le+k*(1080-2*le)/9,yy+6,ch,28,DD,700,ls='0px')
m+=rt(g+250,1318,580,60,30,EB)+rt(g+254,1310,572,56,28,OF)
o+=clip(5,g_(m))
o+=g_(fio+ci(X(4)+850,322,17,TE)+ci(X(4)+845,317,6,CL)+ci(g+156,358,17,TE)+ci(g+151,353,6,CL))

# ---------------------------------------------------------------- 6 fechamento padrão
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'E O SEU?',GO)
o+=box(g+A,250,tit('Você leu o seu<br>até o fim?',OF,108,800,1.06,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Comenta em que página você parou.<br>Vale dizer que foi na capa.</div>'+zp(mt=46,t='A gente lê o contrato com você',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
