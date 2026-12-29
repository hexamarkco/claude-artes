"""Carrossel de 21/04/2027, feriado de Tiradentes. O dente é a folha do calendário."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *

N=6
o=chao(1,GO)+chao(2,TE)+chao(3,CR)+chao(4,DD)+chao(5,SD)+chao(6,TE)
DT='M500 96C420 40 300 0 200 14C70 34 0 150 8 310C16 450 78 540 104 690C126 820 128 1080 238 1096C356 1112 340 760 500 760C660 760 644 1112 762 1096C872 1080 874 820 896 690C922 540 984 450 992 310C1000 150 930 34 800 14C700 0 580 40 500 96Z'
def dente(x,y,s,c,ex=''): return f'<path d="{DT}" fill="{c}" transform="translate({x} {y}) scale({s})" {ex}/>'
# 1
o+=clip(1,g_(ci(1010,250,330,'#dfb361')))
o+=f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><defs><clipPath id="dt">{dente(110,478,.86,"#000")}</clipPath></defs>{dente(110,478,.86,OF)}<g clip-path="url(#dt)"><rect x="0" y="470" width="1080" height="206" fill="{TE}"/></g>'+tx(545,646,'ABRIL',88,OF,800,ls='.05em')+tx(530,1044,'21',390,DD,800,ls='-.045em')+rt(300,420,44,150,22,DD)+rt(736,420,44,150,22,DD)+'</svg>'
o+=olho(A,96,'FERIADO DE TIRADENTES',TE)+box(A,140,tit('Dente não<br>respeita feriado',DD,118,800,1))
# 2
g=X(2); o+=clip(2,g_(dente(g+520,760,.86,'#94361a')))
o+=pg(2,N,GO)+olho(g+A,96,'DOEU E ESTÁ TUDO FECHADO?',GO)
o+=box(g+A-14,150,'24h',f'font:800 450px/.9 Sora;letter-spacing:-.055em;color:{GO};white-space:nowrap')
o+=box(g+A,610,tit('Urgência não espera o feriado acabar.',OF,82,800,1.04)+f'<div style="font:400 40px/1.44 Poppins;color:#f3dcc0;margin-top:32px">Com plano odontológico, ela é liberada 24 horas depois do início do contrato. E o atendimento tem que ser imediato.</div>','width:880px')
# 3
g=X(3); o+=pg(3,N,TE)+olho(g+A,96,'A PERGUNTA DE SEMPRE',TE)+box(g+A,150,tit('O plano de saúde cobre dentista?',DD,104,800,1.02),'width:900px')
o+=g_(dente(g+92,500,.4,TE)+f'<g transform="translate({g+588} 500) scale(.4)"><path d="{DT}" fill="none" stroke="{CO}" stroke-width="22" stroke-dasharray="70 46" stroke-linecap="round"/></g>'+tx(g+292,665,'com',72,OF)+tx(g+788,665,'sem',72,CO))
o+=box(g+A,990,f'<div style="font:800 46px/1.08 Sora;letter-spacing:-.05em;color:{TE}">Com odonto</div><div style="font:400 35px/1.4 Poppins;color:{TX};margin-top:14px">Canal, limpeza e urgência entram.</div>','width:400px')
o+=box(g+588,990,f'<div style="font:800 46px/1.08 Sora;letter-spacing:-.05em;color:#8c5a3c">Sem odonto</div><div style="font:400 35px/1.4 Poppins;color:{TX};margin-top:14px">O dentista sai<br>do seu bolso.</div>','width:400px')
o+=box(g+A,1226,'Está escrito na carteirinha ou no contrato.','font:500 30px Poppins;color:#7d5c47')
# 4 a boca como lista
g=X(4); o+=pg(4,N,GO)+olho(g+A,96,'ABRE A BOCA',GO)+box(g+A,150,tit('O que o odonto<br>tem que cobrir',OF,100,800,1.02))
C=['Consulta','Raio X','Limpeza','Restauração','Canal','Extração']
for k,t in enumerate(C):
    x=g+A+(k%3)*304; y=440+(k//3)*318
    o+=g_(rt(x,y,288,292,0,OF) if 0 else pa(f'M{x} {y+60}q0 -60 60 -60h168q60 0 60 60v{150 if k<3 else 170}q0 {82 if k<3 else 62} -144 {82 if k<3 else 62}t-144 -{82 if k<3 else 62}Z',OF))
    o+=box(x,y+44,f'<div style="display:flex;justify-content:center">{ic(["chat-teardrop-text","scan","sparkle","puzzle-piece","tooth","arrow-fat-line-up"][k],86,TE)}</div><div style="font:800 38px/1 Sora;letter-spacing:-.05em;color:{DD};margin-top:26px;text-align:center">{t}</div>','width:288px')
o+=box(g+A,1108,f'<div style="font:800 40px/1.2 Sora;letter-spacing:-.045em;color:{GO}">Costuma ficar de fora</div><div style="font:400 36px/1.4 Poppins;color:{PS};margin-top:10px">Aparelho, implante e clareamento, a não ser que o plano inclua.</div>','width:880px')
# 5
g=X(5); o+=clip(5,g_(dente(g+610,-330,.8,'#dcc3a6')))
o+=pg(5,N,TE)+olho(g+A,96,'ENQUANTO NÃO CHEGA LÁ',TE)+box(g+A,150,tit('Três coisas<br>que ajudam',DD,108,800,1.02),'width:800px')
o+=box(g+A,440,''.join(f'<div class="f" style="gap:34px;margin-bottom:30px"><div class="f" style="width:140px;height:140px;border-radius:50%;background:{TE};justify-content:center;flex:none">{ic(i,76,GO)}</div><div><div style="font:800 44px/1.08 Sora;letter-spacing:-.05em;color:{DD}">{t}</div><div style="font:400 34px/1.36 Poppins;color:{TX};margin-top:8px">{s}</div></div></div>' for i,t,s in (('drop-half-bottom','Bochecho morno com sal','meia colher de chá em um copo'),('snowflake','Gelo por fora, no rosto','enrolado em um pano, 15 minutos'),('ice-cream','Nada gelado, quente ou doce','até o dentista olhar'))),'width:900px')
o+=box(g+A,1010,f'<div class="f" style="background:{RU};border-radius:28px;padding:34px 38px;gap:30px;width:896px">{ic("warning",84,GO)}<div style="font:600 37px/1.32 Poppins;color:{OF}">Febre, ou inchaço no rosto ou embaixo da língua? Vá ao hospital.</div></div>')
# 6
g=X(6); o+=clip(6,g_(dente(g+430,900,.9,'#94361a')))
o+=pg(6,N,GO)+olho(g+A,96,'CONTA PARA A GENTE',GO)+box(g+A,150,tit('Qual foi a pior hora que o seu dente escolheu para doer?',OF,106,800,1.03)+f'<div style="font:400 40px/1.42 Poppins;color:#f3dcc0;margin-top:34px">Natal, casamento, avião. Vale tudo.</div>','width:900px')
o+=box(g+A,900,zp(mt=0,t='Quer incluir o odonto?',s='A Kifer compara para você, link na bio.'))+lock(g+A,1140,GO,OF)
render(__file__, o, N)
