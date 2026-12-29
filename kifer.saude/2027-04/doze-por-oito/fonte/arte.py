"""Carrossel de 26/04/2027, Dia Nacional de Prevenção e Combate à Hipertensão. O número 12 apertado pela braçadeira do aparelho de pressão."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,PS)+chao(2,TE)+chao(3,CR)+chao(4,GO)+chao(5,SD)+chao(6,DD)
# 1 o contorno do 12 em Sora 800, já deformado, está em doze.txt (feito por doze.py)
DOZE=(pathlib.Path(__file__).parent/'doze.txt').read_text()
o+=clip(1,g_(ci(540,1000,520,'#ecc2b0')))
o+=g_(pa(DOZE,TE))
o+=g_(tr(f'M870 960C1010 980 1040 1120 1100 1170S1290 1230 1330 1130',DD,26))
o+=g_(rt(196,800,700,210,46,DD)+rt(196,800,150,210,46,RU)+rt(300,800,46,210,0,RU)+''.join(rt(232,846+j*34,78,12,6,'#8a3618') for j in range(4)))
o+=box(388,852,'por 8',f'font:800 104px/1 Sora;letter-spacing:-.055em;color:{GO};white-space:nowrap')
o+=olho(A,96,'26/04, DIA DA HIPERTENSÃO',TE)+box(A,142,tit('12 por 8 não é<br>mais nota 10',DD,128,800,1))
# 2 a pera e o aviso
g=X(2)
o+=clip(2,g_(gt(pa('M0 -150C70 -150 60 -90 90 -40C130 30 130 170 0 170C-130 170 -130 30 -90 -40C-60 -90 -70 -150 0 -150Z',GO)+rt(-34,-196,68,60,14,DD)+tr('M-50 40C-54 90 -30 120 0 126',OF,14),f'translate({g+262} 980) rotate(14)')))
o+=pg(2,N,GO)+olho(g+A,96,'O QUE MUDOU',GO)
o+=box(g+A,150,tit('Virou pré-hipertensão.',OF,118,800,1)+f'<div style="font:400 40px/1.44 Poppins;color:#f3dcc0;margin-top:34px;width:860px">A diretriz brasileira de 2025 baixou a régua. Quem tem 12 por 8 não está doente, mas acabou de receber um aviso.</div>','width:920px')
o+=box(g+480,850,tit('Não é doença.<br>É alerta.',GO,78,800,1.06),'width:560px;white-space:nowrap')
# 3 a régua
g=X(3); o+=pg(3,N,TE)+olho(g+A,96,'ONDE VOCÊ ESTÁ',TE)+box(g+A,150,tit('A régua nova',DD,132,800,1))
for y,h_,c,a,b,ct,cs in ((330,250,SD,'menos de 12 por 8','Normal',DD,TX),(596,310,GO,'de 12 a 13,9 por 8 a 8,9','Pré-hipertensão',DD,'#4a2a14'),(922,370,TE,'14 por 9 ou mais','Hipertensão',OF,'#f3dcc0')):
    o+=g_(rt(g+A,y,896,h_,34,c))+box(g+A+46,y,f'<div><div style="font:800 {76 if h_<300 else 82}px/1 Sora;letter-spacing:-.06em;color:{ct}">{b}</div><div style="font:500 38px/1.3 Poppins;color:{cs};margin-top:14px">{a}</div></div>',f'width:820px;height:{h_}px;display:flex;align-items:center')
o+=box(g+A+46,1218,'confirmada em dois dias diferentes, pelo médico',f'font:500 30px Poppins;color:{PS}')
# 4 medir certo
g=X(4); o+=pg(4,N,TE)+olho(g+A,96,'ANTES DE SE ASSUSTAR',TE)+box(g+A,150,tit('Meça do<br>jeito certo',DD,132,800,.98))
o+=box(g+A,500,''.join(f'<div class="f" style="gap:34px;padding:27px 0;border-top:4px solid #c99c50"><div style="font:800 104px/.86 Sora;letter-spacing:-.07em;color:{TE};width:150px;flex:none">{n}</div><div style="font:500 40px/1.25 Poppins;color:{DD}">{t}</div></div>' for n,t in (('5','minutos sentado, em silêncio'),('0','conversa, café ou cigarro na hora'),('3','medidas, com 1 minuto de pausa'),('1','aparelho de braço, não de pulso'))),'width:896px')
# 5 o que baixa
g=X(5); o+=clip(5,g_(ci(g+1000,240,300,'#dcc3a6')))
o+=pg(5,N,TE)+olho(g+A,96,'O QUE BAIXA SEM REMÉDIO',TE)+box(g+A,150,tit('Quatro ajustes<br>de rotina',DD,112,800,1))
for k,(i,t,s_) in enumerate((('grains','5 g de sal','no máximo, por dia'),('sneaker-move','150 minutos','por semana, a pé'),('moon-stars','Sono bom','e menos estresse'),('beer-stein','Menos álcool','e nada de cigarro'))):
    x=g+A+(k%2)*456; y=452+(k//2)*404
    o+=g_(rt(x,y,440,388,34,(TE,DD,DD,TE)[k]))+box(x+38,y+42,f'{ic(i,104,GO)}<div style="font:800 54px/1 Sora;letter-spacing:-.055em;color:{OF};margin-top:44px;white-space:nowrap">{t}</div><div style="font:400 33px/1.3 Poppins;color:{PS};margin-top:14px">{s_}</div>','width:380px')
o+=box(g+A,1272,'Remédio, só com receita. E não pare o seu por conta própria.',f'font:500 29px Poppins;color:#7d5c47')
# 6
g=X(6); o+=clip(6,g_(tr(f'M{g-30} 1180H{g+330}L{g+390} 1080L{g+470} 1300L{g+540} 1140L{g+580} 1180H{g+1120}','#4a3022',26)))
o+=pg(6,N,GO)+olho(g+A,96,'RESPONDE SEM CONSULTAR',GO)+box(g+A,150,tit('Quando você mediu a sua pela última vez?',OF,122,800,1)+f'<div style="font:400 40px/1.42 Poppins;color:{PS};margin-top:34px">Marca quem foge do aparelho. Uma medida por ano já é um bom começo.</div>','width:896px')
o+=box(g+A,890,zp(mt=0,t='Quer um cardiologista perto de casa?',s='A Kifer mostra a rede, link na bio.'))+lock(g+A,1240,GO,OF)
render(__file__, o, N)
