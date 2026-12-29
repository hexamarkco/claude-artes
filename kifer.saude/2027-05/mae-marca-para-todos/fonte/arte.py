"""Carrossel de 07/05/2027, véspera do Dia das Mães. A agenda da geladeira tem a consulta de todo mundo, menos a dela. O vale-consulta é para printar e mandar.
A foto da capa não está no repositório. Ela veio do site da Kifer. Passe o caminho em KIFER_FOTO_MAE."""
import sys, pathlib, os
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,DD)+chao(2,CR)+chao(3,GO)+chao(4,DD)+chao(5,RU)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def htx(x,y,t,s,c,ex=''): return f'<text x="{x}" y="{y}" font-family="Hand" font-size="{s}" fill="{c}" {ex}>{t}</text>'
# ------------------------------------------------ 1 foto
FOTO=os.environ.get('KIFER_FOTO_MAE',str(raiz/'fora-do-repositorio/mae-e-filha.jpg'))
o+=clip(1,foto(0,0,1080,1350,FOTO,1180,-52,-150)+box(0,560,'','width:1080px;height:790px;background:linear-gradient(180deg,#2e1a1100 0%,#2e1a11cc 42%,#2e1a11 78%)'))
o+=olho(A,880,'09/05, DIA DAS MÃES',GO)+box(A,926,tit('Mãe marca a consulta<br>de todo mundo.',OF,72,300,1.1,'-.04em')+tit('E a dela?',GO,176,800,1.0,'-.05em'),'width:960px')
# ------------------------------------------------ 2 geladeira
g=X(2)
o+=box(g,0,'',f'width:1080px;height:1350px;background:{GO}')+clip(2,g_(rt(g+40,-40,W+16,1480,0,CR)+rt(X(3)+44,-40,12,1480,0,'#dccbb7')+rt(g+40,236,W+16,10,0,'#d8c8b6')+rt(g+70,60,26,140,13,CO)+rt(g+70,290,26,300,13,CO)),2)
o+=pg(2,N,TE)+box(g+140,86,tit('A agenda da família',DD,72,800,1.0,'-.045em'),'width:760px')
# folha
f=rt(0,0,820,960,8,OF)+rt(0,0,820,118,8,TE)+rt(0,90,820,28,0,TE)+tx(44,78,'MAIO',58,OF,800,'start','-.02em')+ptx(776,76,'quem vai aonde',32,PS,500,'end')
L=(('Léo','dentista','terça, 15h','tooth',CL),('Bia','pediatra','quarta, 9h','baby',GO),('Pai','exame de sangue','quinta, 7h','drop',TE),('Vô','cardiologista','sexta, 14h','heartbeat',RU),('Rex','vacina','sábado, 10h','paw-print',CO))
for k,(n,q,d,i,c) in enumerate(L):
    y=206+k*128
    f+=ci(82,y,42,c)+icg(i,82,y,50,OF if c!=GO else DD)+tx(150,y+2,n,42,DD,800,'start','-.03em')+ptx(150,y+38,q,30,TX,400)+ptx(776,y+14,d,34,TE,600,'end')+rt(44,y+63,732,3,0,SD)
y=206+5*128
f+=rt(24,y-58,772,150,16,PS)+ci(82,y+16,42,OF)+icg('question',82,y+16,56,TE)+tx(150,y+30,'Mãe',42,DD,800,'start','-.03em')+rt(290,y+38,250,4,2,CO)+rt(568,y+38,200,4,2,CO)
f+=htx(300,y+26,'depois eu vejo',36,TE,f'transform="rotate(-3 300 {y+26})"')
o+=clip(2,g_(em(f,g+150,300,-1.6)))
def ima(x,y,c,i): return ci(x,y,38,c)+icg(i,x,y,44,OF)
o+=clip(2,g_(ima(g+562,296,CL,'heart')+ima(g+116,1180,DD,'star')))
# ------------------------------------------------ 3 conversa, os meses passam
g=X(3)
o+=pg(3,N,TE)+olho(g+A,98,'QUANDO PERGUNTAM DELA',TE)+box(g+A,146,tit('A resposta dela<br>é sempre outra',DD,100,800,1.02,'-.04em'),'width:930px')
B=((A,440,'janeiro','Depois eu vejo isso.',OF,DD,CO),(A+50,606,'março','É só cansaço.',OF,DD,CO),(A+100,772,'abril','Não tenho tempo agora.',OF,DD,CO),(A+150,938,'maio','Semana que vem eu marco.',TE,OF,GO))
def balao(x,y,mes,t,c,ct,cm):
    w=len(t)*25+110
    return rt(x,y,w,136,34,c)+poli([(x+54,y+110),(x-22,y+164),(x+6,y+64)],c)+ptx(x+44,y+50,mes,28,cm,600)+tx(x+42,y+103,t,48,ct,700,'start','-.035em')
o+=clip(3,g_(''.join(balao(g+a,*r) for a,*r in B)))
o+=box(g+A,1160,f'<div style="font:500 37px/1.42 Poppins;color:{DD}">Ela lembra da vacina do cachorro.<br>Só esquece de se colocar na lista.</div>','width:896px')
# ------------------------------------------------ 4 lista
g=X(4)
o+=pg(4,N,GO)+olho(g+A,98,'O QUE FICOU PARA DEPOIS',GO)+box(g+A,146,tit('A lista dela',OF,124,800,1.0,'-.045em'),'width:930px')
pap=pa('M0 0L896 0L896 800'+''.join(f'L{896-k*56-28} {832 if k%2==0 else 800}' for k in range(16))+'L0 800Z',OF)
I=(('Pressão','uma vez por ano, dos 20 em diante','gauge'),('Preventivo','dos 25 aos 64 anos','flower-lotus'),('Mamografia','dos 40 aos 74 anos','first-aid-kit'),('Dentista e vista','ela só marca para os outros','eyeglasses'))
for k,(t,s,i) in enumerate(I):
    y=112+k*182
    pap+=rt(56,y-46,92,92,20,PS)+icg(i,102,y,60,TE)+tx(186,y-6,t,52,DD,800,'start','-.04em')+ptx(186,y+42,s,33,TX,500)+rt(782,y-32,64,64,14,'none',f'stroke="{CO}" stroke-width="6"')
    if k<3: pap+=rt(56,y+88,790,3,0,SD)
o+=clip(4,g_(gt(pap,f'translate({g+92} 322)')))
o+=box(g+A,1196,f'<div style="font:500 33px/1.42 Poppins;color:{PS}">E o que mais o médico dela pedir.</div>','width:896px')
# ------------------------------------------------ 5 vale
g=X(5)
o+=pg(5,N,OF)+olho(g+A,98,'PRESENTE QUE NÃO VEM EM CAIXA',GO,24)+box(g+A,146,tit('Tira print e<br>manda para ela',OF,108,800,1.02,'-.045em'),'width:930px')
vw,vh=904,700
v=pa(f'M28 0L{vw-28} 0A28 28 0 0 0 {vw} 28L{vw} {vh-28}A28 28 0 0 0 {vw-28} {vh}L28 {vh}A28 28 0 0 0 0 {vh-28}L0 28A28 28 0 0 0 28 0Z',GO)
v+=f'<rect x="26" y="26" width="{vw-52}" height="{vh-52}" rx="18" fill="none" stroke="{TE}" stroke-width="4"/>'
v+=tx(70,150,'VALE UMA',52,TE,700,'start','.04em')+tx(62,280,'consulta',144,DD,800,'start','-.055em')
v+=em(ci(0,0,84,TE)+icg('stethoscope',0,0,104,GO),vw-140,150,8)
for k,(i,t) in enumerate((('car','com carona'),('hand-heart','companhia na espera'),('coffee','e café depois'))):
    y=378+k*72; v+=icg(i,94,y,50,TE)+ptx(140,y+12,t,37,DD,500)
v+=rt(62,602,vw-124,3,0,TE)+ptx(66,652,'Para a minha mãe',31,TE,600)+ptx(vw-66,652,'validade, este mês',31,TE,600,'end')
o+=clip(5,g_(em(v,g+90,496,-3)))
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'FELIZ DIA DAS MÃES',GO)
o+=box(g+A,250,tit('Marca a sua mãe.<br>Depois, a consulta.',OF,96,800,1.08,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Marca ela aqui nos comentários.<br>E conta qual consulta ela vive adiando.</div>'+zp(mt=46,t='Não sabe onde ela pode ir?',s='A gente procura na rede, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
