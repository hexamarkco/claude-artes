"""Carrossel de 28/06/2027, Dia do Orgulho. Nome social no plano de saúde. A carteirinha gigante da capa sai com uma faixa de seis cores da marca, que passa para o slide 2 e volta do 4 para o 5, sempre saindo por baixo."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,GO)+chao(2,DD)+chao(3,CR)+chao(4,PS)+chao(5,GO)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def txt(x,y,l,s,c,w=500,lh=1.42,wd=896): return box(x,y,f'<div style="font:{w} {s}px/{lh} Poppins;color:{c}">{l}</div>',f'width:{wd}px')
F=(TE,RU,CL,PS,OF,CO)
def faixa(d,w=26,cs=F):
    """seis listras paralelas que seguem a mesma curva; d recebe o deslocamento vertical"""
    return ''.join(tr(d(k*w),c,w+1,'stroke-linecap="butt"') for k,c in enumerate(cs))
# ------------------------------------------------ 1 carteirinha gigante
o+=g_(faixa(lambda k:f'M-20 {1010+k}C260 {880+k} 560 {1230+k} 900 {1160+k}S1420 {1020+k} 1960 {1420+k}',34))
ca=rt(-440,-280,880,560,44,TE)+pa('M-396 -280L396 -280A44 44 0 0 1 440 -236L440 -130L-440 -130L-440 -236A44 44 0 0 1 -396 -280Z',DD)
ca+=tx(-384,-184,'PLANO DE SAÚDE',38,GO,700,'start','.12em')+icg('heartbeat',360,-206,84,GO)
ca+=ptx(-384,-50,'nome',34,PS,400)+rt(-384,-20,560,122,14,DD)+ptx(-384,176,'número',30,PS,400)+tx(-384,232,'000 1234 5678 90',46,OF,600,'start','.02em')
et=rt(-316,-84,632,168,16,OF)+f'<text x="0" y="40" text-anchor="middle" font-family="Hand" font-size="124" fill="{TE}">Marina</text>'
o+=box(A,150,tit('O nome certo',DD,132,800,.98,'-.055em')+tit('na carteirinha',DD,112,300,1.08,'-.05em'),'width:960px')
o+=clip(1,g_(em(ca+em(et,-60,42,-4),540,800,-5,1.0)))
# ------------------------------------------------ 2 sala de espera
g=X(2)
o+=pg(2,N,GO)+olho(g+A,98,'NA SALA DE ESPERA',GO)
o+=box(g+A,146,tit('Chamaram<br>o nome errado',OF,112,800,.99,'-.05em'),'width:940px')
o+=clip(2,g_(rt(g+A,470,896,330,36,'#4a2a1c')+rt(g+A+28,498,840,274,20,TE)+tx(g+A+76,592,'SENHA 042',38,PS,700,'start','.1em')+rt(g+A+76,636,460,84,10,DD)+icg('speaker-high',g+A+730,636,170,GO)))
o+=txt(g+A,846,'Todo mundo olha, e a consulta nem começou.<br>Para uma pessoa trans, pode ser motivo para<br>não voltar. <span style="color:'+GO+'">Nome social</span> é o nome pelo qual<br>ela se reconhece e é conhecida.',35,'#f3dcc0',lh=1.4)
# ------------------------------------------------ 3 o que a ANS diz
g=X(3)
o+=pg(3,N,TE)+olho(g+A,98,'E O PLANO COM ISSO?',TE)
o+=box(g+A,146,tit('O sistema não<br>é desculpa',DD,122,800,.98,'-.05em'),'width:940px')
mo=rt(-330,-250,660,440,32,DD)+rt(-300,-220,600,360,16,OF)+rt(-60,190,120,70,0,DD)+rt(-150,250,300,30,14,DD)
mo+=ptx(-256,-150,'nome social',30,TX,500)+rt(-256,-128,512,92,14,PS)+tx(-230,-64,'Marina',56,TE,800,'start','-.04em')+rt(-20,-108,8,54,4,TE)
mo+=ptx(-256,10,'mostrar na carteirinha',30,TX,500)+rt(156,-24,100,54,27,TE)+ci(228,3,20,OF)+rt(-256,60,230,54,27,RU)+ptx(-141,97,'salvar',28,OF,600,'middle')
o+=clip(3,g_(em(mo,g+540,720)))
o+=txt(g+A,1026,'Ainda não existe uma regra só para isso nos<br>planos. Mas a área técnica da ANS já disse<br>que o cadastro <b style="color:'+TE+'">não impede</b> a operadora de<br>usar o nome social, até na carteirinha.',36,DD)
# ------------------------------------------------ 4 como pedir
g=X(4)
o+=g_(faixa(lambda k:f'M{g+400} {1420+k}C{g+620} {1250+k} {g+820} {1110+k} {g+1080} {1130+k}S{g+1560} {1300+k} {g+1980} {1420+k}',22,(TE,RU,CL,DD,OF,CO)))
o+=pg(4,N,TE)+olho(g+A,98,'COMO PEDIR',TE)+box(g+A,146,tit('Peça por escrito',DD,112,800,1.0,'-.055em'),'width:940px')
for k,(a,b) in enumerate((('Mande para a operadora','pelo aplicativo, e-mail ou central.<br>Diga o nome que deve aparecer.'),('Guarde o protocolo','com a data e o nome<br>de quem atendeu.'),('Negaram? Leve à ANS','no 0800 701 9656 ou no site,<br>com o protocolo em mãos.'))):
    y=330+k*262
    o+=g_(rt(g+A,y,896,232,32,OF)+rt(g+A,y,150,232,32,TE)+rt(g+A+110,y,40,232,0,TE)+tx(g+A+75,y+148,str(k+1),96,GO,800,ls='-.05em'))
    o+=box(g+A+190,y+36,f'<div style="font:800 48px/1.1 Sora;letter-spacing:-.045em;color:{DD}">{a}</div><div style="font:500 33px/1.4 Poppins;color:{TX};margin-top:12px">{b}</div>','width:690px')
# ------------------------------------------------ 5 cartorio
g=X(5)
o+=pg(5,N,TE)+olho(g+A,98,'E NO DOCUMENTO?',TE)+box(g+A,146,tit('Muda no cartório',DD,110,800,1.0,'-.055em'),'width:940px')
do=rt(-240,-300,480,620,14,OF)+rt(-216,-276,432,572,6,'none',f'stroke="{GO}" stroke-width="6"')+icg('scales',0,-196,90,TE)+tx(0,-104,'CERTIDÃO',44,DD,800,ls='.04em')+f'<text x="0" y="10" text-anchor="middle" font-family="Hand" font-size="96" fill="{TE}">Marina</text>'+rt(-150,30,300,5,2,SD)+''.join(rt(-170,74+k*34,340 if k<3 else 210,12,6,SD) for k in range(4))+em(ci(0,0,62,TE)+''.join(em(rt(-9,-76,18,30,6,TE),0,0,a) for a in range(0,360,30))+icg('check-fat',0,0,58,GO),140,236)
o+=clip(5,g_(em(do,g+330,740,-4)))
for k,(i,t) in enumerate((('user','a partir<br>dos 18 anos'),('file-x','sem laudo médico'),('gavel','sem juiz nem advogado'))):
    y=446+k*186
    o+=g_(ci(g+674,y+46,46,TE)+icg(i,g+674,y+46,54,GO))+box(g+744,y+6,f'<div style="font:800 40px/1.12 Sora;letter-spacing:-.04em;color:{DD};min-height:84px;display:flex;align-items:center">{t}</div>','width:270px')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=chao(6,TE)+clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'28/06, DIA DO ORGULHO',GO)
o+=box(g+A,250,tit('Respeito não<br>tem carência',OF,112,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Manda para quem precisa saber<br>que dá para pedir.</div>'+zp(mt=46,t='Dúvida sobre o seu cadastro?',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
