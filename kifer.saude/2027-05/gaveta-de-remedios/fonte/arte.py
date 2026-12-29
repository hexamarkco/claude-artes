"""Carrossel de 05/05/2027, Dia Nacional do Uso Racional de Medicamentos. A gaveta aberta ocupa os slides 1 e 2, a casa em corte mostra onde guardar e a cartela passa do 4 para o 5."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,GO,2)+chao(3,TE)+chao(4,CR)+chao(5,PS)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def linhas(x,y,w,n,c,d=16,e=6): return ''.join(rt(x,y+k*d,w*(1,.86,.94,.7,.9,.6)[k%6],e,e/2,c) for k in range(n))
def cartela(cols,rows,vaz=(),c=OF,p=CL,furo='#cdb79d',corte=False):
    w,h_=cols*62+26,rows*62+26
    q=rt(-w/2,-h_/2,w,h_,12,c)
    if corte: q=poli([(-w/2,-h_/2),(w/2,-h_/2),(w/2,h_/2-92),(w/2-54,h_/2-70),(w/2-88,h_/2-14),(w/2-128,h_/2),(-w/2,h_/2)],c)
    for i in range(cols):
        for j in range(rows):
            x,y=-w/2+44+i*62,-h_/2+44+j*62
            if corte and i==cols-1 and j==rows-1: continue
            q+=ci(x,y,23,furo if (i,j) in vaz else p)+('' if (i,j) in vaz else rt(x-12,y-2.5,24,5,2,'#00000026'))
    return q
def frasco(c=TE,t=GO,rot=OF,nivel=None): return rt(-64,-104,128,250,26,c)+rt(-34,-146,68,46,6,c)+rt(-44,-186,88,50,10,t)+rt(-64,-34,128,120,0,rot)+rt(-40,-14,80,12,6,c)+rt(-40,14,56,9,4,SD)+rt(-40,34,68,9,4,SD)
def pote(c=RU): return rt(-58,-60,116,150,20,c)+rt(-66,-104,132,50,10,OF)+rt(-58,-20,116,66,0,OF)+rt(-36,-4,72,10,5,c)+rt(-36,18,48,8,4,SD)
def colirio(): return rt(-28,-30,56,96,14,OF)+pa('M-20 -30L-8 -78L8 -78L20 -30Z',CL)+rt(-28,0,56,34,0,CL)
def termo(): return rt(-130,-15,230,30,15,OF)+rt(80,-9,64,18,9,CO)+rt(-92,-8,110,16,4,DD)+tx(-36,7,'36,5',17,GO,700,ls='0px')
def pilha(): return rt(-50,-19,90,38,6,CO)+rt(-50,-19,34,38,6,GO)+rt(40,-8,10,16,2,OF)
def sache(): return poli([(-46,-34),(-38,-28),(-30,-34),(-22,-28),(-14,-34),(-6,-28),(2,-34),(10,-28),(18,-34),(26,-28),(34,-34),(42,-28),(46,-34),(46,34),(-46,34)],CL)+rt(-30,-8,60,26,4,GO)
def chave(): return ci(-44,0,28,CO)+ci(-44,0,12,DD)+rt(-20,-7,86,14,3,CO)+rt(40,5,10,18,2,CO)+rt(56,5,10,13,2,CO)
def capsula(a=TE,b=OF): return rt(-32,-15,34,30,15,a)+rt(-4,-15,36,30,15,b)+rt(-14,-15,14,30,0,a)+rt(0,-15,12,30,0,b)
def pill(c=OF): return ci(0,0,24,c)+rt(-13,-3,26,6,3,'#0000002a')
def bula(): return poli([(-110,-80),(-30,-92),(-30,84),(-110,96)],OF)+poli([(-30,-92),(50,-80),(50,96),(-30,84)],SD)+poli([(50,-80),(124,-92),(124,84),(50,96)],OF)+linhas(-98,-58,58,8,'#c3ad93')+linhas(-18,-62,56,8,'#b79f83')+linhas(62,-62,52,8,'#c3ad93')
def cabo(x,y): return tr(f'M{x} {y}C{x+90} {y-120} {x+190} {y+60} {x+110} {y+110}C{x+30} {y+150} {x+20} {y+30} {x+150} {y+20}C{x+260} {y+10} {x+250} {y+130} {x+330} {y+120}',CR,11)+em(rt(-32,-24,50,48,8,CR)+rt(-50,-15,20,7,2,CO)+rt(-50,8,20,7,2,CO),x,y,-50)
# ------------------------------------------------ 1 e 2, a gaveta
gx,gw=70,2010; y0,y1=516,1190
gav=rt(0,y0-32,2160,32,0,'#cfa45c')
gav+=rt(gx,y0-32,gw,y1-y0+70,0,RU)+rt(gx+34,y0,gw-68,y1-y0,0,DD)+rt(gx+34,y0,gw-68,30,0,EB)
frente=rt(gx-24,y1,gw+48,100,14,TE)+rt(gx-24,y1,gw+48,16,8,'#9d3a1c')+''.join(ci(k,y1+58,27,GO)+ci(k-6,y1+52,9,OF) for k in (540,1620))
it=em(cartela(5,3,((0,0),(2,1),(4,2),(3,0))),310,740,-12)+em(frasco(TE,GO),196,1010,14)+em(pote(),560,960,-6)+em(colirio(),730,700,28)
it+=em(capsula(),390,960,30)+em(capsula(CL,GO),440,1070,-40)+em(pill(),380,1130)+em(pill(GO),700,1100)+em(pill(PS),586,740)
it+=em(termo(),820,870,-22)+em(sache(),846,1090,12)+em(pilha(),560,660,30)+em(pilha(),672,830,-64)
it+=cabo(972,700)+em(chave(),946,1000,-30)
it+=em(bula(),1470,740,8)+em(frasco(CO,TE),1294,1000,-16)+em(cartela(4,2,((1,0),(3,1)),PS,TE,'#d2aa9a',True),1610,1040,10)+em(pill(CL),1420,1130)+em(capsula(GO,TE),1445,980,60)
it+=em(pote(CL),1890,990,8)+em(pilha(),1750,700,14)+em(capsula(),1990,820,70)+em(pill(),1300,690)+em(sache(),1940,680,-20)+em(pill(GO),1846,806)
o+=g_(gav+gt(it,'translate(0 -36)')+frente)
o+=olho(A,96,'05/05, USO RACIONAL DE REMÉDIO',TE)+box(A,140,tit('A gaveta',TE,196,800,.9,'-.05em')+tit('de remédios da sua casa',DD,80,800,1.0,'-.045em').replace('<div style="','<div style="margin-top:30px;'),'width:960px')
g=X(2); o+=pg(2,N,TE)+box(g+A,150,tit('Tem de tudo, até remédio',DD,71,800,1.05,'-.04em')+f'<div style="font:500 36px/1.42 Poppins;color:{TX};margin-top:20px">Pilha, carregador velho, sachê de molho.<br>E um xarope que ninguém sabe de quando é.</div>','width:910px')
def etq(x,y,t,r): return box(x,y,t,f'background:{OF};color:{TE};font:600 32px/1 Poppins;padding:15px 20px;border-radius:10px;white-space:nowrap;transform:rotate({r}deg)')
o+=etq(g+110,1090,'xarope de quando?',-3)+etq(g+400,850,'cadê a validade?',3)+etq(g+634,1096,'de quem era isso?',-3)

# ------------------------------------------------ 3, a casa em corte
g=X(3)
o+=pg(3,N,GO)+olho(g+A,98,'ONDE GUARDAR',GO)+box(g+A,146,tit('A casa inteira<br>não serve',OF,104,800,1.0,'-.04em'),'width:930px')
cx=g+92; cw=896
c=poli([(cx-34,560),(cx+cw/2,404),(cx+cw+34,560)],CL)+rt(cx+690,430,70,100,0,CL)+rt(cx,560,cw,590,0,OF)
# banheiro
c+=rt(cx+18,578,420,268,0,PS)+''.join(rt(cx+18,578+k*54,420,3,0,OF) for k in range(1,5))
c+=rt(cx+60,628,120,120,60,OF)+rt(cx+72,640,96,96,48,'#d9e0da')+rt(cx+50,782,140,26,10,OF)+rt(cx+104,806,34,40,0,OF)+tr(f'M{cx+290} 640L{cx+290} 606L{cx+370} 606L{cx+370} 626',CO,12)+pa(f'M{cx+334} 654C{cx+334} 616 {cx+406} 616 {cx+406} 654Z',CO)+''.join(rt(cx+342+k*20,664+(k%2)*22,6,34,3,CO) for k in range(4))
# armario do quarto, o certo
c+=rt(cx+458,578,420,268,0,GO)+rt(cx+640,600,200,246,6,TE)+rt(cx+652,612,86,222,4,RU)+rt(cx+742,612,86,222,4,DD)+rt(cx+742,676,86,8,0,CO)+rt(cx+742,756,86,8,0,CO)+em(pote(CL),cx+785,652,0,.3)+em(rt(-40,-26,80,52,4,OF)+rt(-40,-8,80,16,0,CL),cx+785,652,0,.01)+ci(cx+728,724,6,GO)
c+=rt(cx+478,790,140,56,10,OF)+rt(cx+478,768,56,34,10,CR)+rt(cx+470,740,14,106,4,RU)
# cozinha
c+=rt(cx+18,866,420,266,0,SD)+rt(cx+60,1000,150,132,6,DD)+rt(cx+78,1040,114,72,6,CL)+rt(cx+60,990,150,14,4,EB)+rt(cx+84,936,96,52,8,RU)+rt(cx+72,926,120,14,6,TE)+rt(cx+230,1010,190,122,4,CO)+rt(cx+222,998,206,16,4,TE)+tr(f'M{cx+110} 908C{cx+96} 894 {cx+124} 888 {cx+110} 874M{cx+150} 908C{cx+136} 894 {cx+164} 888 {cx+150} 874',OF,8)
# garagem
c+=rt(cx+458,866,420,266,0,CR)+pa(f'M{cx+500} 1096L{cx+500} 1034C{cx+500} 1014 {cx+530} 1010 {cx+566} 1006C{cx+596} 960 {cx+620} 944 {cx+680} 944C{cx+744} 944 {cx+766} 968 {cx+792} 1006C{cx+832} 1010 {cx+844} 1026 {cx+844} 1052L{cx+844} 1096Z',RU)+pa(f'M{cx+596} 1004C{cx+616} 974 {cx+632} 964 {cx+666} 964L{cx+666} 1004Z',OF)+pa(f'M{cx+682} 964C{cx+724} 962 {cx+742} 976 {cx+760} 1004L{cx+682} 1004Z',OF)+''.join(ci(cx+k,1098,34,DD)+ci(cx+k,1098,14,CO) for k in(578,766))+ci(cx+820,916,30,GO)
c+=rt(cx-34,1150,cw+68,16,4,CL)
def marca(x,y,ok): return ci(x,y,36,DD if not ok else TE)+(tr(f'M{x-13} {y-13}L{x+13} {y+13}M{x+13} {y-13}L{x-13} {y+13}',OF,9) if not ok else tr(f'M{x-16} {y+1}L{x-4} {y+13}L{x+17} {y-12}',OF,9))
c+=marca(cx+400,620,0)+marca(cx+400,906,0)+marca(cx+500,906,0)+marca(cx+500,620,1)
o+=clip(3,g_(c))
o+=box(g+A,1190,f'<div style="font:500 34px/1.42 Poppins;color:#f3dcc0">Umidade, fogão e sol estragam o remédio. Prefira um armário <b style="color:{GO}">fresco, seco, alto e fechado</b>.</div>','width:900px')

# ------------------------------------------------ 4, a cartela sem caixa
g=X(4)
o+=pg(4,N,TE)+olho(g+A,98,'A CAIXA E A BULA',TE)+box(g+A,146,tit('Cartela solta<br>não tem idade',DD,108,800,1.0,'-.04em'),'width:930px')
cz=em(rt(-250,-190,500,380,14,RU)+rt(-250,-190,500,92,14,TE)+rt(-250,-120,500,30,0,TE)+rt(-214,-160,190,30,8,OF)+rt(-214,-50,300,20,10,GO)+rt(-214,-12,220,14,7,PS)+rt(-214,14,250,14,7,PS),g+398,710,-7,1.14)
cz+=em(rt(0,0,316,118,10,OF)+tx(22,46,'validade 08/2027',29,TE,700,'start','-.01em')+tx(22,90,'lote 0412',29,DD,400,'start','-.01em'),g+162,772,-7,1.14)
o+=clip(4,g_(cz))
o+=g_(em(cartela(7,4,((0,0),(1,2),(3,1),(5,3),(6,0)),'#e9d9c6',CL,'#c3ab8f',True),X(5)+6,664,14,1.12))
o+=mao('e a validade?',g+758,916,37,TE,-5)
o+=box(g+A,1060,f'<div style="font:500 38px/1.42 Poppins;color:{DD}">É na caixa que ficam a validade, o lote e a bula. Guarde <b style="color:{TE}">tudo junto</b>, e nunca passe o remédio para um potinho.</div>','width:896px')

# ------------------------------------------------ 5, para onde vai
g=X(5)
o+=pg(5,N,TE)+box(g+262,98,'',f'')+box(g+300,150,tit('Venceu<br>ou sobrou?',DD,108,800,1.0,'-.04em'),'width:720px')
def nao(x,y,ico,t):
    return ci(x,y,74,OF)+icg(ico,x,y,84,CO)+tr(f'M{x-52} {y+52}L{x+52} {y-52}',TE,13)+f'<text x="{x}" y="{y+126}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="34" fill="{DD}">{t}</text>'
o+=clip(5,g_(nao(g+520,532,'trash','lixo')+nao(g+720,532,'toilet','vaso')+nao(g+920,532,'drop','pia')))
# coletor da farmacia
f=rt(g+92,960,896,320,34,TE)+rt(g+136,912,300,368,22,RU)+rt(g+136,912,300,70,22,CL)+rt(g+186,936,200,22,11,DD)+ci(g+286,1080,66,OF)+rt(g+271,1038,30,84,5,TE)+rt(g+244,1065,84,30,5,TE)+rt(g+176,1180,220,18,9,GO)+rt(g+206,1212,160,14,7,PS)
f+=em(rt(-54,-36,108,72,8,OF)+rt(-54,-12,108,20,0,CL),g+330,866,-14)+em(capsula(TE,OF),g+426,800,30)+em(pill(GO),g+486,880)
o+=clip(5,g_(f))
o+=box(g+474,998,f'<div style="font:800 41px/1.08 Sora;letter-spacing:-.04em;color:{GO}">Farmácia com coletor</div><div style="font:500 33px/1.42 Poppins;color:{OF};margin-top:16px">Não achou? Leve ao posto de saúde. Sobra de antibiótico também vai para lá.</div>','width:496px')

# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'VAI LÁ OLHAR',GO)
o+=box(g+A,250,tit('Qual é a validade<br>mais antiga aí?',OF,102,800,1.06,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Abre a gaveta e comenta o ano.<br>Ganha quem achar a relíquia.</div>'+zp(mt=46,t='Remédio é com o seu médico',s='O plano é com a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
