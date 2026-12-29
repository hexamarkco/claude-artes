"""Carrossel de 18/06/2027. Queimadura na festa junina. Fogueira feita de tubos de pasta na capa, e o varal de bandeirinhas passa da capa para o slide 2 e do 4 para o 5."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
import math
N=6
o=chao(1,DD)+chao(2,GO)+chao(3,TE)+chao(4,PS)+chao(5,CR)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def tubo(c,c2,txt,ct):
    return rt(-330,-34,52,68,12,DD if c!=DD else CO)+pa('M-286 -34C-262 -40 -254 -72 -226 -76L270 -84L270 84L-226 76C-254 72 -262 40 -286 34Z',c)+rt(262,-96,44,192,6,c2)+''.join(rt(270+k*11,-88,4,176,0,'#00000022') for k in range(3))+pa('M-226 34L262 34L262 84L-226 76C-240 74 -248 60 -254 44Z',c2)+tx(24,14,txt,72,ct,800,ls='-.045em')
def chama(c1,c2,c3):
    return pa('M0 -420C40 -300 190 -220 190 -30C190 90 100 160 0 160C-100 160 -190 90 -190 -30C-190 -130 -130 -170 -110 -260C-80 -220 -60 -200 -50 -170C-30 -250 -30 -340 0 -420Z',c1)+pa('M10 -230C40 -150 128 -110 128 10C128 100 70 150 0 150C-70 150 -128 100 -128 14C-128 -50 -90 -80 -74 -130C-54 -104 -44 -90 -38 -70C-24 -120 -10 -170 10 -230Z',c2)+pa('M4 -80C24 -30 70 0 70 62C70 112 38 146 0 146C-38 146 -70 112 -70 66C-70 20 -20 -14 4 -80Z',c3)
def varal(x0,y0,x1,y1,bar,n,cs,fio,s=1):
    P=lambda t:(x0+(x1-x0)*t, y0+(y1-y0)*t+4*bar*t*(1-t))
    d=f'M{x0} {y0}'+''.join(f'L{P(k/40)[0]:.1f} {P(k/40)[1]:.1f}' for k in range(1,41))
    q=tr(d,fio,6)
    for k in range(n):
        t=(k+.5)/n; x,y=P(t); a=math.degrees(math.atan2((y1-y0)+4*bar*(1-2*t),x1-x0))
        q+=em(poli([(-40,0),(40,0),(40,104),(0,70),(-40,104)],cs[k%len(cs)]),x,y,a,s)
    return q
# ------------------------------------------------ 1 fogueira de pasta
o+=g_(varal(-40,20,1400,30,96,15,(GO,CL,PS,RU,OF),CO,.86))
o+=box(A,232,tit('Pasta de dente',GO,112,800,1.0,'-.05em')+tit('é para dente',OF,112,300,1.02,'-.05em'),'width:960px')
o+=clip(1,g_(em(chama(RU,CL,GO),540,870,0,.96)+''.join(em(ci(0,0,r,GO),x,y) for x,y,r in((300,760,8),(812,700,10),(850,860,6),(250,930,7),(770,590,6)))+em(tubo(PS,'#dfb5a5','',TE),540,1130,-17,1.1)+em(tubo(OF,SD,'MENTA',TE),540,1122,15,1.1)))
# ------------------------------------------------ 2 o que nao passar
g=X(2)
o+=pg(2,N,DD)+box(g+A,240,tit('Não passe<br>nada disso',DD,120,800,.98,'-.05em'),'width:930px')
manteiga=rt(-110,30,220,26,10,OF)+rt(-86,-30,172,62,8,'#f2cf7c')+rt(-86,-30,172,18,8,'#fbe3a4')+pa('M20 -30L60 -30L60 32L20 32Z','#d9ac50')
cafe=pa('M-72 -50L72 -50L84 66L-84 66Z',CR)+rt(-80,-76,160,32,8,CO)+ci(0,10,34,GO)+gt(pa('M-10 -18C-22 -4 -20 14 -4 20C12 10 8 -8 -10 -18Z',TE)+pa('M12 -18C26 -6 22 14 6 20C0 8 2 -8 12 -18Z',TE),'translate(-1 8)')
gelo=rt(-70,-60,96,96,14,OF)+rt(-58,-48,40,16,8,SD)+gt(rt(-34,-34,92,92,14,CR)+rt(-22,-22,36,14,7,SD),'translate(14 12) rotate(10)')
pasta=em(tubo(OF,SD,'',TE),6,0,-24,.32)
def nao(x,y,nome,arte,r):
    q=rt(-210,-205,420,384,40,TE)+em(arte,0,-42,0,1.35)+tx(0,132,nome,46,OF,800,ls='-.045em')+ci(176,-176,46,DD)+tr('M158 -194L194 -158M194 -194L158 -158',GO,13)
    return em(q,x,y,r)
o+=clip(2,g_(nao(g+314,730,'pasta',pasta,-2)+nao(g+766,730,'manteiga',manteiga,2)+nao(g+314,1142,'pó de café',cafe,2)+nao(g+766,1142,'gelo',gelo,-2)))
# ------------------------------------------------ 3 agua
g=X(3)
o+=pg(3,N,GO)+olho(g+A,98,'O QUE FUNCIONA',GO)+box(g+A,160,tit('Água fria,<br>corrente',OF,124,800,.98,'-.05em'),'width:930px')
tor=rt(-300,-120,380,84,0,SD)+rt(-320,-150,40,144,10,CO)+pa('M80 -120C190 -120 210 -60 210 40L126 40C126 -10 116 -36 80 -36Z',SD)+rt(112,34,112,34,10,CO)+rt(-120,-196,44,80,8,CO)+rt(-188,-226,180,44,22,GO)
o+=clip(3,g_(rt(g+570,746,84,470,0,PS)+rt(g+588,746,18,470,0,OF)+em(tor,g+444,690)+pa(f'M{g+420} 1200C{g+470} 1150 {g+560} 1168 {g+612} 1168S{g+760} 1150 {g+810} 1200L{g+810} 1350L{g+420} 1350Z',PS)))
o+=box(g+A,860,f'<div style="font:800 250px/.8 Sora;letter-spacing:-.07em;color:{GO}">10</div><div style="font:800 54px/1.1 Sora;letter-spacing:-.04em;color:{OF};margin-top:30px">minutos</div>','width:420px')
o+=box(g+700,870,f'<div style="font:500 34px/1.42 Poppins;color:#f3dcc0">Com jato fraco,<br>sem esfregar.<br><br>Depois cobre com um pano limpo e úmido.</div>','width:300px')
# ------------------------------------------------ 4 nao mexa
g=X(4)
o+=g_(varal(g-0+0,0,g+10,0,0,0,(GO,),RU)) if False else ''
o+=g_(varal(g+740,60,g+1640,40,64,10,(TE,GO,CL,RU,CO),DD,.8))
o+=olho(g+A,98,'E TIRA A MÃO',TE)+box(g+A,146,tit('Não fura.<br>Não puxa.',DD,132,800,.98,'-.05em'),'width:930px')
bolha=rt(-200,-20,400,150,0,CL)+pa('M-110 -18C-110 -110 110 -110 110 -18Z',OF)+pa('M-70 -36C-60 -72 -20 -84 6 -82',SD)+em(rt(-6,-96,12,96,6,DD)+ci(0,-92,18,TE),44,-84,34)
roupa=rt(-200,30,400,100,0,CL)+pa('M-70 -130C-40 -100 40 -100 70 -130L120 -112L186 -36L132 4L104 -26L104 66C70 50 40 78 0 62C-40 50 -70 78 -104 62L-104 -26L-132 4L-186 -36L-120 -112Z',TE)+pa('M-70 -130C-40 -100 40 -100 70 -130L54 -134C30 -114 -30 -114 -54 -134Z',GO)+''.join(rt(x,y,30,30,4,RU) for x in(-88,-28,32) for y in(-60,0))
def cart(x,t,s,arte,r,z=1): return em(f'<clipPath id="c{int(x)}"><rect x="-214" y="-270" width="428" height="330" rx="0"/></clipPath>'+rt(-214,-270,428,620,36,OF)+pa('M-178 -270L178 -270A36 36 0 0 1 214 -234L214 60L-214 60L-214 -234A36 36 0 0 1 -178 -270Z',GO)+f'<g clip-path="url(#c{int(x)})">'+em(arte,0,-70,0,1.08)+'</g>'+tx(-176,140,t,50,DD,800,'start','-.045em')+''.join(ptx(-176,196+k*44,l,30,TX,500) for k,l in enumerate(s)),x,810,r,z)
o+=clip(4,g_(cart(g+306,'a bolha',('é a proteção natural','da pele. Estourada,','ela pode infeccionar.'),bolha,-2,1.0)+cart(g+774,'a roupa colada',('se grudou, deixa.','Quem tira é o','profissional de saúde.'),roupa,2,1.0)))
# ------------------------------------------------ 5 quando correr
g=X(5)
o+=pg(5,N,TE) if False else ''
o+=box(g+A,240,tit('Corre para o<br>hospital se',DD,108,800,1.0,'-.05em'),'width:930px')
L=(('for no rosto, mão, pé ou genital','hand'),('for em criança pequena','baby'),('a pele ficar branca ou escura','warning'),('vier de choque ou produto químico','lightning'),('faltar ar depois da fumaça','wind'))
for k,(t,i) in enumerate(L):
    y=540+k*132
    o+=g_(rt(g+A,y,896,112,56,(TE,RU,DD,TE,RU)[k])+ci(g+A+56,y+56,42,GO)+icg(i,g+A+56,y+56,50,DD)+tx(g+A+124,y+70,t,38,OF,800,'start','-.045em'))
o+=box(g+A,1224,f'<div style="font:600 36px/1.4 Poppins;color:{TE}">Emergência é SAMU, 192.</div>','width:896px')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'ANTES DO ARRAIÁ',GO)
o+=box(g+A,250,tit('Manda no grupo<br>da festa',OF,100,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Sempre tem uma tia com um tubo<br>de pasta na bolsa. A gente ama a tia.</div>'+zp(mt=46,t='Sabe onde é a emergência do seu plano?',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
