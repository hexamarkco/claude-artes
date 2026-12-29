"""Carrossel de 23/06/2027, véspera da estreia do Brasil na Copa Feminina. Um campo só corre do slide 2 ao 5, e o traço da prancheta da capa vira o caminho da bola. Sem marca, troféu nem símbolo oficial."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,PS)+chao(2,GO)+chao(3,CR)+chao(4,PS)+chao(5,GO)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def bola(r=44): return ci(0,0,r,OF)+gt(poli([(0,-18),(17,-6),(11,15),(-11,15),(-17,-6)],DD)+''.join(f'<g transform="rotate({k*72})">'+tr('M0 -18L0 -32',DD,5)+pa('M-13 -40L13 -40L8 -31L-8 -31Z',DD)+'</g>' for k in range(5)),f'scale({r/44})')
P1,P2,P3='#8a4a2c','#d99a73','#5a2f1e'
def cabelo(t,c):
    if t=='coque': return ci(0,-644,30,c)+ci(0,-572,60,c)
    if t=='rabo': return pa('M30 -610C110 -620 120 -520 86 -440C76 -500 60 -540 34 -556Z',c)+ci(0,-572,60,c)
    if t=='black': return ci(0,-590,86,c)+ci(-56,-552,46,c)+ci(56,-552,46,c)
    if t=='curto': return ci(0,-574,62,c)+rt(-62,-574,124,50,20,c)
def frente(t,c):
    if t=='black': return pa('M-52 -572C-40 -624 40 -624 52 -572C30 -592 -30 -592 -52 -572Z',c)
    return pa('M-54 -566C-52 -626 52 -626 54 -566C30 -590 0 -596 -20 -596C-36 -590 -46 -580 -54 -566Z',c)
def jog(pele,cab,ct,camisa,cor2,num,pose='pe',luva=None):
    """jogadora de frente, pés em y=0, uns 670 px de altura"""
    b={'pe':'M-86 -440C-126 -380 -132 -330 -120 -270','cima':'M-86 -440C-150 -470 -170 -530 -176 -610','cintura':'M-86 -440C-150 -400 -150 -350 -78 -312'}[pose]
    d={'pe':'M86 -440C126 -380 132 -330 120 -270','cima':'M86 -440C150 -470 170 -530 176 -610','cintura':'M86 -440C150 -400 150 -350 78 -312'}[pose]
    q=cabelo(ct,cab)+tr(b,pele,36)+tr(d,pele,36)
    if luva: q+=''.join(ci(x,y,34,luva)+em(''.join(rt(k*15-7,-46,14,40,7,luva) for k in(-1.4,-.4,.6,1.5)),x,y,r) for x,y,r in((-176,-622,-8),(176,-622,8)))
    q+=''.join(tr(f'M{x} -200L{x*1.12} -60',pele,42)+rt(x*1.12-24,-128,48,104,14,cor2)+rt(x*1.12-(44 if x<0 else 26),-30,70,30,14,DD) for x in(-44,44))
    q+=pa('M-88 -280L88 -280L100 -150L10 -150L0 -200L-10 -150L-100 -150Z',cor2)
    q+=rt(-20,-530,40,50,10,pele)+pa('M-46 -486C-20 -462 20 -462 46 -486L104 -462L138 -388L88 -364L88 -262L-88 -262L-88 -364L-138 -388L-104 -462Z',camisa)+pa('M-46 -486C-20 -462 20 -462 46 -486L36 -490C14 -474 -14 -474 -36 -490Z',cor2)
    q+=tx(0,-312,num,104,cor2,800,ls='-.05em')
    q+=ci(0,-560,52,pele)+frente(ct,cab)+ci(-18,-552,6,DD)+ci(18,-552,6,DD)+tr('M-16 -530C-6 -520 6 -520 16 -530',DD,6)
    return q
# ------------------------------------------------ campo de 2 a 5
G0,G1=X(2),X(6)
c=''.join(rt(G0+k*270,860,270,490,0,'#a9461f' if k%2 else RU) for k in range(16))
L=lambda d:tr(d,'#f0d9c4',9)
c+=L(f'M{G0} 900L{G1} 900')+L(f'M{X(4)} 900L{X(4)} 1350')+L(f'M{X(4)-250} 1350C{X(4)-250} 1210 {X(4)-140} 1120 {X(4)} 1120S{X(4)+250} 1210 {X(4)+250} 1350')
c+=L(f'M{G0} 1010L{G0+300} 1010L{G0+300} 1350')+L(f'M{G1} 1010L{G1-300} 1010L{G1-300} 1350')
def trave(x,s):
    n=''.join(tr(f'M{k*44} 0L{k*44} -330',OF,4) for k in range(1,7))+''.join(tr(f'M0 {-k*44}L300 {-k*44}',OF,4) for k in range(1,8))
    return gt(n+tr('M0 0L0 -340L300 -340L300 0',OF,18),f'translate({x} 1180) scale({s} 1)')
o+=g_(c)+chao(6,TE)
# ------------------------------------------------ 1 prancheta
pr=rt(-430,-520,860,1180,34,CO)+rt(-396,-470,792,1096,18,TE)
pr+=''.join(tr(d,'#b5674a',7) for d in('M-366 100L366 100','M-366 -440L366 -440L366 596L-366 596Z','M-190 596L-190 440L190 440L190 596'))+f'<circle cx="0" cy="100" r="120" fill="none" stroke="#b5674a" stroke-width="7"/>'
pr+=rt(-150,-566,300,92,22,DD)+rt(-70,-612,140,70,26,DD)+ci(0,-584,16,PS)
o+=clip(1,g_(em(pr,540,690,-3)))
o+=box(190,290,f'<div style="transform:rotate(-3deg)">'+tit('Monte a',OF,78,300,1.0,'-.045em')+tit('escalação<br>da sua saúde',GO,110,800,.97,'-.055em').replace('font:','margin-top:8px;font:',1)+'</div>','width:860px')
def xis(x,y,c): return tr(f'M{x-26} {y-26}L{x+26} {y+26}M{x+26} {y-26}L{x-26} {y+26}',c,13)
def bolinha(x,y,c): return f'<circle cx="{x}" cy="{y}" r="28" fill="none" stroke="{c}" stroke-width="13"/>'
o+=g_(''.join(xis(x,y,OF) for x,y in((250,800),(470,930),(760,760)))+''.join(bolinha(x,y,GO) for x,y in((330,1090),(600,1110),(830,960))))
o+=g_(tr(f'M330 1040C360 960 380 900 440 850S620 800 640 900S700 1080 800 1130S1010 1180 {X(2)+30} 1130S{X(2)+220} 1080 {X(2)+262} 1150',OF,11,'stroke-dasharray="4 26"'))
# ------------------------------------------------ titulos
def topo(i,ol,t,ct=DD,ce=TE,s=''): 
    g=X(i); return pg(i,N,ct)+olho(g+A,98,ol,ce)+box(g+A,152,tit(t,ct,112,800,.98,'-.05em')+f'<div style="font:500 36px/1.42 Poppins;color:{ct};margin-top:24px">{s}</div>','width:930px')
# 2 gol
g=X(2); o+=topo(2,'NO GOL','A clínica geral',s='Toda bola passa por ela primeiro.<br>É quem olha o jogo inteiro e chama<br>a especialista certa.')
o+=clip(2,g_(trave(g+560,1.35)+em(jog(P1,DD,'coque',PS,TE,'1','cima',OF),g+762,1230,0,.94)+em(bola(),g+272,1196)))
# 3 zaga
g=X(3); o+=topo(3,'NA ZAGA','A prevenção',s='Vacina em dia, exame de rotina e preventivo.<br>Defesa boa não deixa a doença chegar perto.')
for x,p,h,t,n,nm in((200,P2,'#6b2d17','rabo','2','vacina'),(540,P3,DD,'black','3','check-up'),(880,P2,DD,'curto','4','preventivo')):
    o+=clip(3,g_(em(jog(p,h,t,TE,GO,n,'cintura'),g+x,1180,0,.88)+em(rt(-136,-34,272,68,34,DD)+tx(0,14,nm,38,GO,800,ls='-.04em'),g+x,1262)))
# 4 meio
g=X(4); o+=topo(4,'NO MEIO DE CAMPO','As especialistas',s='Só joga quem está na sua rede. Confere<br>antes se a sua médica foi convocada.')
for x,p,h,t,n,nm in((300,P1,DD,'rabo','8','cardio'),(780,P2,'#6b2d17','coque','5','gineco')):
    o+=clip(4,g_(em(jog(p,h,t,TE,OF,n,'pe' if n=='8' else 'cintura'),g+x,1190,0,.96)+em(rt(-130,-36,260,72,36,DD)+tx(0,15,nm,42,GO,800,ls='-.04em'),g+x,1268)))
o+=clip(4,g_(em(bola(40),g+540,1190)))
# 5 dez
g=X(5); o+=topo(5,'CAMISA 10','É você',s='Quem marca a consulta, faz o exame e<br>volta para mostrar o resultado é você.<br>Sem a dez, o time não anda.')
o+=clip(5,g_(trave(g+640,1.2)+em(jog(P3,DD,'black',DD,GO,'10','cima'),g+330,1250,0,1.02)+em(bola(48),g+770,1010)+''.join(tr(f'M{g+560+k*18} {1150-k*26}L{g+640+k*18} {1100-k*26}',OF,9) for k in range(3))))
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'AMANHÃ TEM BRASIL NO MARACANÃ',GO)
o+=box(g+A,250,tit('Tem posição<br>vazia aí?',OF,112,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Conta qual. E deixa o pronto-socorro<br>no banco, para quando precisar.</div>'+zp(mt=46,t='A gente ajuda a escalar o seu plano',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
