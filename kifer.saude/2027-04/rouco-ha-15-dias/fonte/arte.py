"""Carrossel de 16/04/2027, Dia Mundial da Voz. Cada barra do som é um dia rouco. A 15ª é a que manda procurar o médico."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *

N=6
o=chao(1,DD)+chao(2,GO)+chao(3,CR)+chao(4,TE)+chao(5,SD)+chao(6,DD)
# 1 quinze barras, quinze dias
hs=[330,470,620,420,560,360,480,300,390,250,310,190,240,130]; b=''
for k,h_ in enumerate(hs): b+=rt(60+k*66,985-h_/2,44,h_,22,(CL,PS,RU)[k%3])
b+=rt(984,640,44,690,22,GO)
o+=g_(b)
o+=olho(A,96,'16/04, DIA MUNDIAL DA VOZ',GO)+box(A,146,tit('Rouco há mais<br>de 15 dias?',OF,122,800,1)+'<div style="height:14px"></div>'+tit('Não é charme.',CL,92,300,1))
o+=box(840,566,'dia 15',f'width:188px;text-align:right;font:800 40px Sora;letter-spacing:-.04em;color:{GO}')
# 2 quinze gigante
g=X(2); o+=pg(2,N,TE)+olho(g+A,96,'O LIMITE É',TE)
o+=box(g+A-26,150,'15',f'font:800 640px/.8 Sora;letter-spacing:-.1em;color:{TE};white-space:nowrap')
o+=box(g+A,710,tit('dias. Passou disso,<br>marque o otorrino.',DD,84,800,1.04)+f'<div style="font:400 39px/1.44 Poppins;color:#3f2415;margin-top:32px;width:880px">Rouquidão de gripe ou de grito de gol costuma ir embora sozinha. A que fica precisa ser examinada.</div>')
o+=g_(''.join(rt(X(2)+14+k*66,1350-h_,44,h_+60,22,'#dfb361') for k,h_ in enumerate([70,130,200,110,160,90,210,150,60,120,190,100,170,80,140,60])))
# 3 o que pode ser, com o som diminuindo
g=X(3); o+=pg(3,N,TE)+olho(g+A,96,'O QUE PODE SER',TE)+box(g+A,150,tit('Pode ser simples.<br>Pode não ser.',DD,100))
y=430
for k,(t,w_) in enumerate((('Gripe ou resfriado',12),('Voz usada demais',9),('Refluxo',7),('Calo ou nódulo na prega vocal',5),('Tumor',2))):
    c=RU if k==4 else TE
    o+=box(g+A,y,t,f'font:700 43px/1 Sora;letter-spacing:-.045em;color:{c if k==4 else DD}')
    o+=g_(''.join(rt(g+A+j*40,y+92-(8+((j*37+k*13)%7)*4),20,2*(8+((j*37+k*13)%7)*4),10,c) for j in range(22)))
    y+=158
o+=box(g+A,1238,'Quanto antes descobrir, melhor o tratamento.','width:900px;font:500 29px/1.35 Poppins;color:#7d5c47')
# 4 sinais
g=X(4); o+=clip(4,g_(''.join(rt(g+640+k*88,1350-h_,52,h_+60,26,'#94361a') for k,h_ in enumerate((300,520,760,430,640)))))
o+=pg(4,N,GO)+olho(g+A,96,'NÃO ESPERE OS 15 DIAS',GO)+box(g+A,150,tit('Se junto com a<br>rouquidão vier',OF,104))
o+=box(g+A,480,''.join(f'<div class="f" style="gap:34px;margin-bottom:40px"><div class="f" style="width:122px;height:122px;border-radius:50%;background:{GO};justify-content:center;flex:none">{ic(i,68,TE)}</div><div style="font:700 45px/1.12 Sora;letter-spacing:-.045em;color:{OF}">{t}</div></div>' for i,t in (('fork-knife','dificuldade para engolir'),('circles-three','caroço no pescoço'),('clock-countdown','dor de garganta que não passa'),('chat-circle-slash','pigarro que não vai embora'))),'width:900px')
# 5 quem vive da voz
g=X(5); o+=pg(5,N,TE)+olho(g+A,96,'QUEM VIVE DA VOZ',TE)
o+=box(g+A,150,tit('Professora. Vendedor. Cantor. Pastor.',DD,96,800,1.04)+tit('Mãe de três.',RU,96,800,1.04),'width:900px')
o+=box(g+A,640,''.join(f'<div class="f" style="gap:28px;padding:26px 0;border-top:4px solid #d3b697">{ic(i,68,TE)}<div style="font:500 39px/1.25 Poppins;color:{DD}">{t}</div></div>' for i,t in (('drop','Água durante o dia todo'),('megaphone-simple','Chame de perto, não grite de longe'),('microphone-stage','Microfone em sala cheia'),('cigarette-slash','Cigarro longe, é o maior vilão da laringe'))),'width:896px')
# 6
g=X(6); o+=clip(6,g_(''.join(rt(g+40+k*66,1350-h_/2,44,h_,22,'#432a1d') for k,h_ in enumerate([60,90,110,80,120,140,170,240,320,260,420,300,240,360,280]))))
o+=pg(6,N,GO)+olho(g+A,96,'FALA BAIXINHO AQUI',GO)+box(g+A,150,tit('Quem você conhece que vive rouco?',OF,126,800,1)+f'<div style="font:400 40px/1.42 Poppins;color:{PS};margin-top:34px">Marca essa pessoa. Pelo plano, a consulta com otorrino sai em até 14 dias úteis, depois da carência.</div>','width:896px')
o+=box(g+A,900,zp(mt=0,t='Quer ver os otorrinos da rede?',s='Pergunta para a Kifer, link na bio.'))+lock(g+A,1118,GO,OF)
render(__file__, o, N)
