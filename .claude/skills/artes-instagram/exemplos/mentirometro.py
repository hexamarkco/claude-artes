"""Mentiras que todo mundo conta para o médico, carrossel de 05/04/2027. Tudo em 2D liso.
Ideia: um medidor de mentira que sobe a cada frase e zera quando o médico explica.
O que observar: um objeto gigante por slide, a cor de fundo muda, o ponteiro conta a história, texto curto em cima.
Estado em 29/12/2026: pronto, aguardando o ok deles. Não copie a estrutura em outro tema."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
N=7
bgs=[SD,TE,CR,GO,DD,SD,TE]; o=''.join(chao(i+1,c) for i,c in enumerate(bgs))
def pt(cx,cy,r,v): a=math.pi*(1-v); return cx+r*math.cos(a),cy-r*math.sin(a)
def seg(cx,cy,r0,r1,a,b,c):
    P=[pt(cx,cy,r1,a+(b-a)*k/40) for k in range(41)]+[pt(cx,cy,r0,b-(b-a)*k/40) for k in range(41)]
    return poli(P,c)
NM=['verdade','quase','hum','mentira','cara de pau']
def medidor(i,v,cor,hub,num,nc,ag,R=500,cy=1350,lab=True,x=540):
    cx=X(i)+x; s=''; r0=R*.62
    for k in range(5): s+=seg(cx,cy,r0,R,k/5+.004,(k+1)/5-.004,cor[k][0])
    if lab:
        for k in range(5):
            q='g%d_%d'%(i,k); a,b=pt(cx,cy,R*.765,k/5),pt(cx,cy,R*.765,(k+1)/5)
            s+=f'<path id="{q}" d="M{a[0]:.1f} {a[1]:.1f}A{R*.765} {R*.765} 0 0 1 {b[0]:.1f} {b[1]:.1f}" fill="none"/><text style="font:700 {R*.074:.0f}px Sora;letter-spacing:-.03em" fill="{cor[k][1]}" text-anchor="middle"><textPath href="#{q}" startOffset="50%">{NM[k]}</textPath></text>'
    a=math.pi*(1-v); L=R*.71; w=R*.06; dx,dy=math.cos(a),-math.sin(a); nx,ny=-dy,dx
    s+=poli([(cx+nx*w,cy+ny*w),(cx+dx*L,cy+dy*L),(cx-nx*w,cy-ny*w)],ag,f'stroke="{ag}" stroke-width="10" stroke-linejoin="round"')
    s+=ci(cx,cy,R*.40,hub)
    if num: s+=tx(cx-6,cy-40,num,R*.27,nc,800,ls='-.07em')
    return clip(i,g_(s))
claro=[(OF,TX),(PS,TX),(GO,DD),(CL,DD),(TE,OF)]
o+=medidor(1,.9,[(OF,TX),(PS,TX),(GO,DD),(CL,DD),(TE,OF)],DD,'10',GO,DD,R=500)
o+=olho(A,96,'MENTIRÔMETRO LIGADO',TE)
o+=box(A,150,tit('Mentiras','#872d13',206,800,.9)+'<div style="height:22px"></div>'+tit('que todo mundo conta<br>para o médico',DD,80,600,1.06),'white-space:nowrap')
def sl(i,n,q,s,v,vv,num,cor,hub,nc,ag,c,c2,ac,y=700):
    global o
    o+=medidor(i,vv,cor,hub,num,nc,ag,R=490)
    o+=pg(i,N,ac)+olho(X(i)+A,92,f'MENTIRA {n}',ac)
    o+=box(X(i)+A,166,f'<div style="font:800 {s}px/1 Sora;letter-spacing:-.062em;color:{c}">“{q}”</div><div style="font:500 45px/1.25 Poppins;letter-spacing:-.02em;color:{c2};margin-top:34px">{v}</div>','width:910px')
E_=[(OF,TX),(PS,TX),(GO,DD),(CL,DD),(DD,OF)]
sl(2,1,'Bebo só socialmente.',134,'Socialmente, de quinta a domingo.',.55,'6',[(OF,TX),(PS,TX),(GO,DD),(CL,DD),('#5d1c0a',OF)],DD,GO,DD,OF,'#f3dcc0',GO)
sl(3,2,'Tomei o antibiótico<br>até o fim.',116,'Até o fim da dor. Sobrou meia caixa.',.68,'7',[(OF,TX),(PS,TX),(GO,DD),(CL,DD),(TE,OF)],DD,GO,DD,DD,TX,TE)
sl(4,3,'Faço caminhada todo dia.',128,'Do sofá até a geladeira, ida e volta.',.77,'8',[(OF,TX),(CR,TX),(PS,DD),(CL,DD),(TE,OF)],DD,GO,DD,DD,'#4a2a14',TE)
sl(5,4,'Não pesquisei nada na internet.',112,'Só 14 artigos e um grupo de família.',.93,'10',[(OF,TX),(PS,TX),(GO,DD),(CL,DD),(TE,OF)],OF,TE,OF,OF,PS,GO)
o+=medidor(6,.09,[(TE,OF),('#dcc3a6',TX),('#dcc3a6',TX),('#dcc3a6',TX),('#dcc3a6',TX)],DD,'0',GO,DD,R=490)
o+=pg(6,N,TE)+olho(X(6)+A,92,'POR QUE CONTAR TUDO',TE)
l=lambda i,t:f'<div class="f" style="gap:24px;margin-top:22px">{ic(i,62,TE)}<div style="font:500 35px/1.25 Poppins;color:{TX}">{t}</div></div>'
o+=box(X(6)+A,166,tit('O médico não<br>briga. Ele ajusta.',DD,108,800,1)+'<div style="height:22px"></div>'+l('wine','Álcool muda o efeito de vários remédios')+l('pill','Parar o antibiótico antes pode não resolver')+l('lock-key','E o que você conta ali é sigiloso'),'width:910px')
R7=lambda n,t:f'<div class="f" style="gap:30px;border-top:3px solid #a24a2c;padding:17px 0"><div style="font:800 74px/.9 Sora;letter-spacing:-.06em;color:{GO};width:62px">{n}</div><div style="font:500 37px/1.2 Poppins;color:{OF}">{t}</div></div>'
o+=pg(7,N,GO)+olho(X(7)+A,92,'AGORA CONFESSA',GO)+box(X(7)+A,166,tit('Qual é<br>a sua?',OF,130,800,1.04)+'<div style="height:30px"></div>'+R7(1,'Só socialmente')+R7(2,'Até o fim')+R7(3,'Todo dia')+R7(4,'Não pesquisei nada')+f'<div style="font:500 34px/1.35 Poppins;color:#f3dcc0;margin-top:26px">Comenta o número. A gente não conta<br>para o seu médico.</div>','width:896px')
o+=box(X(7)+A,1050,zp(mt=0),'width:896px')+lock(X(7)+A,1240,GO,OF)
render(__file__, o, N)
