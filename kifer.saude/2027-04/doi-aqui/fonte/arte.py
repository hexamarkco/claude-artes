"""Carrossel de 28/04/2027. Uma pessoa deitada na maca atravessa cinco lâminas, da cabeça aos pés. Cada ponto que dói leva ao médico certo."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=8
o=chao(1,TE)+chao(2,SD)+chao(3,GO)+chao(4,PS)+chao(5,SD)+chao(6,DD)+chao(7,RU)+chao(8,TE)
PELE='#a9633f'; PEL2='#8f5033'; Y=1010
# maca e corpo, contínuos do slide 1 ao 5
m=rt(-60,735,5460,700,0,OF)+rt(150,770,640,480,70,'#efe2d3')
# braços, pernas, tronco
m+=tr(f'M1130 830L2520 800',PELE,112)+tr(f'M1130 1190L2520 1220',PELE,112)+ci(2560,800,66,PELE)+ci(2560,1220,66,PELE)
m+=tr('M1140 832L1560 824',CL,140)+tr('M1140 1188L1560 1196',CL,140)
m+=tr(f'M3000 905L4840 890',DD,206)+tr(f'M3000 1118L4840 1132',DD,206)
m+=rt(4850,800,110,180,20,PELE)+rt(4850,1042,110,180,20,PELE)
m+=rt(4940,780,210,216,90,RU)+rt(4940,1026,210,216,90,RU)+rt(5100,780,54,216,26,DD)+rt(5100,1026,54,216,26,DD)
m+=''.join(tr(f'M{4990+k*36} {y-46}L{4990+k*36} {y+46}',OF,10) for k in range(3) for y in (888,1134))
m+=rt(770,935,260,150,0,PEL2)
m+=pa('M1000 860Q1010 800 1110 790L2960 798Q3010 800 3010 850V1170Q3010 1218 2960 1222L1110 1230Q1010 1220 1000 1160Q960 1010 1000 860Z',CL)
m+=pa('M1000 905Q1090 1010 1000 1115Z',PELE)+rt(2890,794,150,430,40,DD)+rt(2900,794,34,430,0,GO)
m+=''.join(ci(x,Y,13,OF) for x in (1400,1590,1780,1970,2270,2460,2650))
# rosto de frente, deitado (o topo da cabeça aponta para a esquerda)
r_=ci(0,-34,268,DD)+''.join(ci(a,b,96,DD) for a,b in ((-210,-120),(-120,-220),(0,-262),(120,-220),(210,-120)))
r_+=ci(-216,30,46,PELE)+ci(216,30,46,PELE)+pa('M-206 -60C-206 -190 206 -190 206 -60V60C206 190 100 262 0 262C-100 262 -206 190 -206 60Z',PELE)
r_+=pa('M-206 -40C-150 -150 -40 -120 20 -150C90 -110 160 -130 206 -40V-110C160 -210 -160 -210 -206 -110Z',DD)
r_+=tr('M-124 -34L-54 -8',DD,18)+tr('M124 -34L54 -8',DD,18)+tr('M-122 34L-60 34',DD,16)+ci(92,34,38,OF)+ci(80,38,18,DD)+tr('M0 40Q22 92 -10 100',PEL2,14)
r_+=tr('M-58 176Q0 128 58 176',DD,16)+rt(-50,196,0,0,0,DD)
r_+=gt(rt(-74,-19,148,38,19,OF)+rt(-24,-19,48,38,0,SD),'translate(-60 -92) rotate(-14)')
corpo=m+gt(r_,'translate(560 1010) rotate(-90)')
o+=g_(corpo)
def pino(x,y,c=TE): return ci(x,y,40,OF)+ci(x,y,28,c)
def dor(i,x0,t,esp,px,py,ct,ce,cl):
    """legenda em cima, linha reta até o ponto que dói"""
    global o
    g=X(i); o+=g_(tr(f'M{g+px} {500}V{py}',cl,8)+pino(g+px,py,RU))
    o+=box(g+x0,206,f'<div style="font:500 37px/1.28 Poppins;color:{ct};height:96px;display:flex;align-items:flex-end">{t}</div><div style="font:800 54px/1.04 Sora;letter-spacing:-.06em;color:{ce};margin-top:14px">{esp}</div>','width:440px')
# 1
o+=g_(ci(330,1010,44,OF)+ci(330,1010,30,RU))
o+=g_(tr('M330 960V690',GO,8))
o+=olho(A,96,'GUIA PARA SALVAR',GO)+box(A,142,tit('Dói aqui. Que<br>médico eu procuro?',OF,98,800,1.02))+box(262,602,'dói aqui','font:800 48px/1 Sora;letter-spacing:-.05em;padding:22px 30px;border-radius:22px;white-space:nowrap;background:'+GO+';color:'+DD)
# 2 a 5
for i,t,c in ((2,'DO PESCOÇO AO PEITO',TE),(3,'BARRIGA E BRAÇO',TE),(4,'DA CINTURA AO JOELHO',TE),(5,'DO JOELHO AO PÉ',TE)): o+=pg(i,N,c)+olho(X(i)+A,96,t,c)
dor(2,92,'Garganta, nariz<br>e ouvido','Otorrino',130,1010,TX,DD,TE); dor(2,560,'Palpitação<br>e pressão alta','Cardiologista',640,930,TX,DD,TE)
dor(3,92,'Mancha, coceira<br>e queda de cabelo','Dermatologista',240,806,'#4a2a14',DD,TE); dor(3,560,'Azia, refluxo<br>e intestino preso','Gastro',640,1010,'#4a2a14',DD,TE)
dor(4,92,'Ardência<br>para urinar','Urologista<br>ou gineco',140,905,TX,DD,TE); dor(4,560,'Joelho, coluna<br>e junta que trava','Ortopedista',760,900,TX,DD,TE)
dor(5,92,'Varizes e perna<br>que incha','Angiologista',170,892,TX,DD,TE); dor(5,560,'Várias juntas<br>doendo e inchadas','Reumatologista',590,888,TX,DD,TE)
# 6 e tem mais
g=X(6); o+=pg(6,N,GO)+olho(g+A,96,'E TEM MAIS',GO)+box(g+A,150,tit('Não achou o<br>seu ponto?',OF,112,800,1))
o+=box(g+A,440,''.join(f'<div class="f" style="gap:28px;padding:21px 0;border-top:3px solid #523626">{ic(i,66,GO)}<div style="font:400 36px/1.2 Poppins;color:{PS};width:426px">{t}</div><div style="font:800 40px/1.1 Sora;letter-spacing:-.05em;color:{OF};white-space:nowrap">{e}</div></div>' for i,t,e in (('head-circuit','Enxaqueca frequente','Neurologista'),('eye','Vista embaçada','Oftalmologista'),('scales','Peso, tireoide, diabetes','Endócrino'),('cloud-lightning','Ansiedade, insônia','Psiquiatra'),('baby','É criança','Pediatra'))),'width:896px')
o+=box(g+A,1040,f'<div class="f" style="gap:34px;background:{GO};border-radius:30px;padding:36px 40px;width:896px">{ic("stethoscope",110,TE)}<div><div style="font:800 52px/1.05 Sora;letter-spacing:-.055em;color:{DD}">Na dúvida, clínico geral</div><div style="font:500 35px/1.35 Poppins;color:#4a2a14;margin-top:10px">Ele examina e indica quem procurar.</div></div></div>')
# 7 emergência
g=X(7); o+=pg(7,N,OF)+olho(g+A,96,'ISTO NÃO ESPERA CONSULTA',OF)+box(g+A-16,150,'192',f'font:800 520px/.84 Sora;letter-spacing:-.075em;color:{OF};white-space:nowrap')
o+=box(g+A,650,f'<div style="font:800 52px/1.1 Sora;letter-spacing:-.05em;color:{GO};margin-bottom:26px">Ligue para o SAMU se houver</div>'+''.join(f'<div class="f" style="gap:26px;margin-bottom:24px">{ic(i,64,GO)}<div style="font:600 39px/1.25 Poppins;color:{OF}">{t}</div></div>' for i,t in (('heart-break','dor no peito que começa de repente'),('smiley-sad','boca torta ou fala enrolada'),('hand-palm','força que some de um lado do corpo'),('wind','muita dificuldade para respirar'),('lightning','convulsão'))),'width:900px')
# 8
g=X(8); o+=clip(8,g_(ci(g+930,1200,330,'#94361a')+ci(g+930,1200,210,TE)+ci(g+930,1200,110,'#94361a')))
o+=pg(8,N,GO)+olho(g+A,96,'SALVA AGORA, USA DEPOIS',GO)+box(g+A,150,tit('Manda para quem sempre pergunta no grupo da família.',OF,112,800,1.02)+f'<div style="font:400 40px/1.42 Poppins;color:#f3dcc0;margin-top:34px">Qual desses você está adiando?</div>','width:900px')
o+=box(g+A,900,zp(mt=0,t='Quer saber quem atende perto de você?',s='A Kifer procura na rede, link na bio.'))+lock(g+A,1160,GO,OF)
render(__file__, o, N)
