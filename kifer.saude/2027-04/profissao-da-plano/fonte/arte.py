"""Carrossel de 30/04/2027, véspera do Dia do Trabalho. O bolso do uniforme. Cada profissão tem o seu, e o plano cabe dentro."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,TE)+chao(2,CR)+chao(3,SD)+chao(4,GO)+chao(5,DD)+chao(6,TE)
def bolso(x,y,w,h_,c,costura,aba=True):
    b=w*.5; s=pa(f'M{x} {y}H{x+w}V{y+h_-110}Q{x+w} {y+h_-70} {x+w-40} {y+h_-52}L{x+b+30} {y+h_-6}Q{x+b} {y+h_+6} {x+b-30} {y+h_-6}L{x+40} {y+h_-52}Q{x} {y+h_-70} {x} {y+h_-110}Z',c)
    s+=f'<path d="M{x+26} {y+96}V{y+h_-122}Q{x+26} {y+h_-90} {x+54} {y+h_-78}L{x+b} {y+h_-34}L{x+w-54} {y+h_-78}Q{x+w-26} {y+h_-90} {x+w-26} {y+h_-122}V{y+96}" fill="none" stroke="{costura}" stroke-width="6" stroke-dasharray="24 16" stroke-linecap="round"/>'
    if aba: s+=f'<path d="M{x+20} {y+70}H{x+w-20}" stroke="{costura}" stroke-width="6" stroke-dasharray="24 16" stroke-linecap="round"/>'
    return s
def carteira(x,y,s,r,c=OF,c2=TE,txt='Seu plano'):
    return gt(rt(0,0,460,290,30,c)+rt(0,52,460,58,0,c2)+rt(36,146,180,22,11,'#d9c3aa')+rt(36,186,120,22,11,'#d9c3aa')+icg('heartbeat',390,214,96,c2),f'translate({x} {y}) rotate({r}) scale({s})')
def caneta(x,y,s,r,c,c2): return gt(rt(-22,-260,44,420,22,c)+rt(-22,-260,44,110,22,c2)+rt(16,-226,14,150,7,c2),f'translate({x} {y}) rotate({r}) scale({s})')
def regua(x,y,s,r): return gt(rt(-46,-330,92,560,12,GO)+''.join(rt(-46,-300+k*40,44 if k%2 else 28,7,0,TE) for k in range(12)),f'translate({x} {y}) rotate({r}) scale({s})')
# 1 bolso gigante
o+=clip(1,g_(''.join(f'<path d="M{-200+k*150} 1400L{500+k*150} -100" stroke="#8f3217" stroke-width="44"/>' for k in range(10))))
o+=clip(1,g_(caneta(316,800,1.15,-5,DD,GO)+regua(430,800,1.0,3)+carteira(412,590,.98,6)+bolso(170,800,740,680,RU,PS)))
o+=box(250,960,f'<div style="width:580px;border-radius:26px;background:{OF};overflow:hidden"><div style="background:{DD};padding:20px 0;text-align:center;font:700 27px Sora;letter-spacing:.12em;color:{GO}">OLÁ, EU TRABALHO COM</div><div style="height:190px;display:flex;align-items:center;justify-content:center;font:50px/1.2 Hand;color:{TE};white-space:nowrap">de tudo um pouco</div></div>','transform:rotate(-3deg)')
o+=olho(A,96,'VÉSPERA DO DIA DO TRABALHO',GO)+box(A,142,tit('A sua profissão<br>pode dar um plano',OF,108,800,1))
# 2
g=X(2); o+=pg(2,N,TE)+olho(g+A,96,'O NOME É',TE)
o+=box(g+A-4,148,tit('Plano por<br>adesão.',TE,168,800,.94)+f'<div style="font:400 41px/1.45 Poppins;color:{TX};margin-top:40px;width:890px">Quem tem vínculo com uma entidade da sua profissão, como associação, conselho ou sindicato, pode entrar no plano coletivo dela. Sem CNPJ e sem empresa.</div>')
o+=clip(2,g_(carteira(g+380,900,1.12,-7,TE,GO)+bolso(g+92,1090,896,560,SD,TE)))
# 3 quatro bolsos, quatro profissões
g=X(3); o+=pg(3,N,TE)+olho(g+A,96,'QUEM COSTUMA PODER',TE)+box(g+A,150,tit('Qual é o seu<br>uniforme?',DD,108,800,1))
P=(('stethoscope','Saúde',OF,TE,TE),('scales','Advocacia',DD,GO,GO),('compass-tool','Engenharia',RU,PS,OF),('chalkboard-teacher','Educação',GO,TE,TE),('briefcase','Administração',CL,DD,DD),('student','Estudantes',TE,PS,GO))
for k,(i,t,c,cs,ci_) in enumerate(P):
    x=g+A+(k%3)*306; y=440+(k//3)*430
    o+=g_(bolso(x,y,284,340,c,cs))+box(x,y+118,f'<div style="display:flex;justify-content:center">{ic(i,112,ci_)}</div>','width:284px')+box(x,y+352,t,f'width:284px;text-align:center;font:700 35px/1.1 Sora;letter-spacing:-.045em;color:{DD}')
o+=box(g+A,1284,'Servidores públicos e outras áreas, conforme a entidade.','font:500 28px Poppins;color:#7d5c47')
# 4 documentos
g=X(4); o+=pg(4,N,TE)+olho(g+A,96,'O QUE VOCÊ MOSTRA',TE)+box(g+A,150,tit('Um destes já abre<br>a conversa',DD,100,800,1.02))
for k,(i,t,c,ct,r) in enumerate((('identification-card','Carteira do conselho',TE,OF,-3),('certificate','Diploma',OF,DD,2),('student','Comprovante de matrícula',DD,OF,-2),('handshake','Filiação à associação<br>ou ao sindicato',RU,OF,0))):
    o+=box(g+A,430+k*206,f'<div class="f" style="gap:34px;height:184px;background:{c};border-radius:30px;padding:0 44px;width:896px">{ic(i,92,GO if c!=OF else TE)}<div style="font:700 44px/1.12 Sora;letter-spacing:-.045em;color:{ct}">{t}</div></div>')
o+=box(g+A,1268,'Cada entidade tem a sua lista. A gente confere antes.','font:500 30px Poppins;color:#4a2a14')
# 5 letra miúda
g=X(5); o+=pg(5,N,GO)+olho(g+A,96,'A LETRA MIÚDA, BEM GRANDE',GO)+box(g+A,150,tit('Leia antes de colocar no bolso',OF,108,800,1.02),'width:900px')
o+=box(g+A,480,''.join(f'<div style="padding:34px 0;border-top:4px solid #5a3a28"><div style="font:800 52px/1.08 Sora;letter-spacing:-.055em;color:{GO}">{t}</div><div style="font:400 37px/1.4 Poppins;color:{PS};margin-top:12px">{s_}</div></div>' for t,s_ in (('O reajuste não tem teto da ANS','É negociado entre a operadora, a administradora e a entidade.'),('Existe carência','Pergunte se dá para reduzir com o plano que você já tem.'),('O vínculo precisa continuar','Saiu da entidade, pode perder o plano.'))),'width:896px')
# 6
g=X(6); o+=clip(6,g_(bolso(g+500,860,640,640,'#94361a','#b04a24')))
o+=pg(6,N,GO)+olho(g+A,96,'FELIZ DIA DO TRABALHO',GO)+box(g+A,150,tit('Comenta a sua profissão.',OF,118,800,1.02)+f'<div style="font:400 41px/1.42 Poppins;color:#f3dcc0;margin-top:36px;width:840px">A gente procura se existe uma entidade para você.</div>','width:896px')
o+=box(g+A,850,zp(mt=0,t='Prefere no particular?',s='Chama a Kifer no link da bio.'))+lock(g+A,1120,GO,OF)
render(__file__, o, N)
