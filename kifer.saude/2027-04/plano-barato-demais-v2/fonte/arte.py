"""Carrossel de 19/04/2027. A bandeira vermelha do golpe. A da capa passa para o slide 2, e cada sinal de alerta é uma bandeira fincada.
Versão 2: no slide 3, a taxa de adesão paga ao corretor vira exceção, como a Luiza explicou em 29/12/2026."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *

N=6
o=chao(1,SD)+chao(2,CR)+chao(3,DD)+chao(4,GO)+chao(5,CR)+chao(6,TE)
def bandeira(x,y,w,h_,c,a=70):
    return pa(f'M{x} {y}C{x+w*.25} {y-a} {x+w*.36} {y+a} {x+w*.6} {y}S{x+w*.88} {y-a*.7} {x+w} {y+a*.1}V{y+h_+a*.1}C{x+w*.88} {y+h_-a*.7} {x+w*.8} {y+h_-a*.6} {x+w*.6} {y+h_}S{x+w*.25} {y+h_-a} {x} {y+h_}Z',c)
# 1
o+=clip(1,g_(ci(960,1330,330,'#dcc3a6')))
o+=g_(bandeira(150,250,1190,760,RU)+rt(92,150,58,1300,29,DD)+ci(121,150,52,GO))
o+=box(226,356,tit('Plano barato',OF,112,800,1)+tit('demais?',OF,196,800,.98),'white-space:nowrap')
o+=box(230,792,'Pode ser golpe.',f'font:700 60px/1 Sora;letter-spacing:-.05em;color:{GO}')
o+=box(230,1120,'4 bandeiras vermelhas<br>para ver antes de pagar',f'font:600 42px/1.3 Poppins;color:{DD}')
# 2
g=X(2); o+=pg(2,N,TE)
o+=box(g+340,330,tit('Preço bom existe.',DD,92,800,1.03)+'<div style="height:22px"></div>'+tit('Milagre, não.',RU,92,800,1.03),'width:680px')
o+=box(g+A,1060,'O golpe imita proposta, logo e até a foto do vendedor. Conta quantas destas já apareceram na sua conversa.',f'width:890px;font:400 40px/1.44 Poppins;color:{TX}')
# 3 e 4 sinais fincados
def sinal(i,n,x,y,t,s,cb,cm,ct,cs,cn):
    global o
    g=X(i); o+=g_(rt(g+A,y,24,440,12,cm)+bandeira(g+A+24,y+22,250,190,cb,20)+tx(g+A+140,y+168,str(n),150,cn))
    o+=box(g+A+320,y+8,f'<div style="font:800 58px/1.05 Sora;letter-spacing:-.055em;color:{ct}">{t}</div><div style="font:400 35px/1.4 Poppins;color:{cs};margin-top:18px">{s}</div>','width:600px')
o+=pg(3,N,GO)+olho(X(3)+A,96,'BANDEIRA VERMELHA',GO)
sinal(3,1,0,210,'Mensalidade no Pix<br>de uma pessoa','Ela vai para a operadora ou a administradora. No plano por adesão, só a taxa de adesão vai para o corretor.',RU,GO,OF,PS,OF)
sinal(3,2,0,760,'Carência zero<br>para tudo','Redução de carência existe. Mas ela vem escrita na proposta, com cada prazo.',RU,GO,OF,PS,OF)
o+=pg(4,N,TE)+olho(X(4)+A,96,'BANDEIRA VERMELHA',TE)
sinal(4,3,0,210,'Não sabe o registro na ANS','A operadora e o plano têm um número cada um. Você pode pedir os dois.',RU,DD,DD,'#4a2a14',OF)
sinal(4,4,0,760,'Pague agora,<br>leia depois','Oferta pode ter prazo. Contrato que ninguém deixa ler, não.',RU,DD,DD,'#4a2a14',OF)
# 5 conferir
g=X(5); o+=pg(5,N,TE)+olho(g+A,96,'ANTES DE PAGAR',TE)+box(g+A,150,tit('Confira em<br>cinco minutos',DD,112,800,1.02),'width:860px')
L=(('magnifying-glass','Busque o registro no site da ANS','da operadora e do plano'),('receipt','Leia quem recebe no boleto','antes de confirmar o pagamento'),('phone-call','Ligue para a operadora','pelo telefone do site oficial'),('files','Pergunte se é individual ou coletivo','o reajuste muda de um para o outro'))
o+=box(g+A,432,''.join(f'<div class="f" style="gap:32px;margin-bottom:34px"><div class="f" style="width:150px;height:150px;border-radius:26px;background:{GO};justify-content:center;flex:none">{ic(i,82,TE)}</div><div><div style="font:800 42px/1.1 Sora;letter-spacing:-.05em;color:{DD}">{t}</div><div style="font:400 33px/1.35 Poppins;color:{TX};margin-top:8px">{s}</div></div></div>' for i,t,s in L),'width:910px')
# 6
g=X(6); o+=clip(6,g_(bandeira(g+560,840,760,420,'#94361a',50)+rt(g+520,800,40,700,20,'#94361a')))
o+=pg(6,N,GO)+olho(g+A,96,'NA DÚVIDA',GO)+box(g+A,150,tit('Recebeu uma oferta estranha? Manda para a gente olhar.',OF,108,800,1.03)+f'<div style="font:400 40px/1.42 Poppins;color:#f3dcc0;margin-top:34px;width:840px">E marca aquele parente<br>que clica em tudo.</div>','width:896px')
o+=box(g+A,930,zp(mt=0,t='Manda a proposta no WhatsApp',s='A gente confere com você. Link na bio.'))+lock(g+A,1180,GO,OF)
render(__file__, o, N)
