"""Carrossel de 14/06/2027, Dia Mundial do Doador de Sangue, com cara de aplicativo de paquera. O cartão de perfil deslizado na capa passa para o slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,GO)+chao(2,TE)+chao(3,CR)+chao(4,PS)+chao(5,DD)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def cor(c): return pa('M0 92C-140 6 -128 -92 -58 -92C-24 -92 -6 -70 0 -50C6 -70 24 -92 58 -92C128 -92 140 6 0 92Z',c)
def gota(c=RU,c2='#963b1a',cara='pisca',t=''):
    q=pa('M0 -210C70 -100 150 -20 150 70C150 160 84 214 0 214C-84 214 -150 160 -150 70C-150 -20 -70 -100 0 -210Z',c)+pa('M0 -210C70 -100 150 -20 150 70C150 160 84 214 0 214C70 190 104 130 96 60C88 -20 40 -110 0 -210Z',c2)
    if cara=='pisca': q+=ci(-52,30,24,OF)+ci(-46,34,12,DD)+tr('M28 34C40 18 64 18 76 34',DD,10)+tr('M-34 92C-14 120 30 120 50 88',DD,11)
    if cara=='oculos': q+=rt(-96,2,84,54,20,DD)+rt(4,2,84,54,20,DD)+rt(-20,16,32,10,3,DD)+tr('M-26 98C-6 114 22 114 40 96',DD,11)
    if cara=='feliz': q+=ci(-52,30,24,OF)+ci(-46,34,12,DD)+ci(46,30,24,OF)+ci(52,34,12,DD)+pa('M-44 82L44 82C40 126 -40 126 -44 82Z',DD)+pa('M-24 106C-10 92 14 92 24 106C10 118 -10 118 -24 106Z',CL)
    return q
def perfil(fundo,tipo,frase,g_cara,cg,cg2,sub):
    q=rt(-300,-390,600,780,44,OF)+f'<clipPath id="p{tipo[0]}{len(frase)}"><rect x="-300" y="-390" width="600" height="540" rx="44"/></clipPath><g clip-path="url(#p{tipo[0]}{len(frase)})">'+rt(-300,-390,600,540,0,fundo)+ci(0,-90,250,'#ffffff26')+em(gota(cg,cg2,g_cara),0,-110,0,1.0)+'</g>'
    return q+tx(-256,240,tipo,92,DD,800,'start','-.05em')+ptx(-256,300,frase,34,TX,500)+ptx(-256,346,sub,30,CO,500)
def foto_(fundo,c,c2,cara):
    return rt(-300,-390,600,780,44,OF)+rt(-272,-362,544,724,26,fundo)+ci(0,-10,250,'#ffffff40')+em(gota(c,c2,cara),0,-20,0,1.06)
def botao(x,y,c,i,ct,s=62): return ci(x,y,s,c)+icg(i,x,y,s*1.05,ct)
# ------------------------------------------------ 1 aplicativo
o+=box(A,92,tit('Qual é o',DD,84,300,1.0,'-.045em')+tit('seu tipo?',TE,186,800,.96,'-.055em'),'width:960px')
o+=g_(em(foto_(PS,CL,'#c4653a','feliz'),900,850,13,.9))
o+=clip(1,g_(em(perfil(TE,'O negativo','Dá certo com todo mundo','pisca',RU,'#963b1a','9% dos brasileiros'),420,812,-5,.94)+botao(410,1238,OF,'x',TE,64)+botao(670,1238,TE,'heart',GO,64)))
# ------------------------------------------------ 2 quem combina com quem
g=X(2)
o+=pg(2,N,GO)+olho(g+A,98,'COMPATIBILIDADE',GO)
o+=box(g+A,146,tit('Deu match?',OF,150,800,1.0,'-.05em'),'width:930px')
T=('O−','O+','A−','A+','B−','B+','AB−','AB+'); D={'O−':T,'O+':('O+','A+','B+','AB+'),'A−':('A−','A+','AB−','AB+'),'A+':('A+','AB+'),'B−':('B−','B+','AB−','AB+'),'B+':('B+','AB+'),'AB−':('AB−','AB+'),'AB+':('AB+',)}
x0,y0,cw,ch=g+330,520,82,80
t=rt(g+300,360,W-300-A+0,880,30,DD) if False else rt(x0-128,404,128+8*cw+24,8*ch+142,30,DD)
t+=ptx(x0-104,462,'recebe',28,GO,600)+ptx(x0-104,502,'doa',28,PS,600)
for k,a in enumerate(T):
    t+=tx(x0+k*cw+41,488,a,29 if len(a)>2 else 34,GO,800,ls='-.03em')+tx(x0-64,y0+k*ch+54,a,38,PS,800,ls='-.03em')
    for j,b in enumerate(T): t+=em(cor(CL),x0+j*cw+41,y0+k*ch+42,0,.29) if b in D[a] else ci(x0+j*cw+41,y0+k*ch+40,6,'#5a3a2a')
o+=clip(2,g_(t))
o+=box(g+200,1196,f'<div style="font:500 34px/1.4 Poppins;color:#f3dcc0">O negativo serve para todos. Por isso é tão procurado na emergência.</div>','width:790px')
# ------------------------------------------------ 3 perfil ideal
g=X(3)
o+=pg(3,N,TE)+olho(g+A,98,'O QUE O HEMOCENTRO PROCURA',TE)+box(g+A,146,tit('Perfil ideal',DD,124,800,1.0,'-.05em'),'width:930px')
pf=rt(0,0,896,830,44,OF)+pa('M44 0L852 0A44 44 0 0 1 896 44L896 330L0 330L0 44A44 44 0 0 1 44 0Z',GO)+f'<clipPath id="pf"><rect width="896" height="330" rx="0"/></clipPath><g clip-path="url(#pf)">'+em(gota(TE,'#6f2410','oculos'),700,190,0,.72)+'</g>'+tx(48,150,'Você',118,DD,800,'start','-.055em')+ptx(52,212,'em busca de algo sério',36,TX,500)
I=(('cake','de 16 a 69 anos','antes dos 18, com autorização'),('scales','50 kg ou mais','e se sentindo bem no dia'),('identification-card','documento com foto','o digital também vale'),('fork-knife','de barriga cheia','sem comida gordurosa antes'))
for k,(i,a,b) in enumerate(I):
    x=48+(k%2)*424; y=408+(k//2)*204
    pf+=rt(x,y-30,78,78,18,PS)+icg(i,x+39,y+9,50,TE)+tx(x,y+100,a,35,DD,800,'start','-.045em')+ptx(x,y+140,b,25,TX,500)
o+=clip(3,g_(gt(pf,f'translate({g+A} 340)')))
o+=box(g+A,1204,f'<div style="font:500 31px/1.42 Poppins;color:{DD}">Primeira doação, só até os 60 anos.</div>','width:896px')
# ------------------------------------------------ 4 agora nao
g=X(4)
o+=pg(4,N,TE)+olho(g+A,98,'NÃO É VOCÊ, É O MOMENTO',TE)+box(g+A,146,tit('Remarca se',DD,124,800,1.0,'-.05em'),'width:930px')
C=(('thermometer','está com gripe ou resfriado','espera sarar primeiro',TE,OF,-3),('pencil-line','fez tatuagem há pouco','de 7 dias a 4 meses',RU,OF,3),('syringe','tomou vacina esses dias','o prazo muda com a vacina',GO,DD,-2),('moon','dormiu mal essa noite','precisa de 6 horas de sono',DD,OF,2))
for k,(i,a,b,c,ct,r) in enumerate(C):
    q=rt(-448,-86,896,172,32,c)+ci(-354,0,56,OF if c!=GO else TE)+icg(i,-354,0,68,TE if c!=GO else OF)+tx(-268,-6,a,43,ct,800,'start','-.045em')+ptx(-268,46,b,33,ct,500)
    o+=clip(4,g_(em(q,g+540,420+k*204,r*.6)))
o+=box(g+A,1210,f'<div style="font:500 33px/1.42 Poppins;color:{DD}">Na dúvida, conta tudo na entrevista de lá.</div>','width:896px')
# ------------------------------------------------ 5 encontro
g=X(5)
o+=pg(5,N,GO)+olho(g+A,98,'O PRIMEIRO ENCONTRO',GO)+box(g+A,146,tit('Dura 45 minutos',OF,99,800,1.0,'-.05em'),'width:930px')
bol=rt(-60,-352,120,44,14,CO)+rt(-26,-392,52,60,10,CO)+rt(-170,-320,340,500,46,OF)+pa('M-146 -120C-90 -150 -50 -96 0 -118C50 -140 90 -96 146 -122L146 126C146 146 134 156 118 156L-118 156C-134 156 -146 146 -146 126Z',RU)+rt(-100,-286,200,92,14,SD)+tx(0,-222,'450 ml',48,TE,800,ls='-.04em')+ci(-44,16,18,OF)+ci(-40,19,9,DD)+ci(44,16,18,OF)+ci(48,19,9,DD)+tr('M-28 62C-10 82 14 82 30 60',DD,9)+rt(-90,176,24,40,6,CO)+rt(-12,176,24,40,6,CO)+rt(66,176,24,40,6,CO)
o+=clip(5,g_(tr(f'M{g+252} 950C{g+250} 1060 {g+120} 1080 {g+150} 1180S{g+420} 1250 {g+560} 1200S{g+800} 1160 {g+884} 1204',CL,14)+em(bol,g+252,720,-3)+em(cor(CL),g+926,1216,0,.42)))
for k,(a,b) in enumerate((('Cadastro','com o seu documento'),('Conversa','perguntas e pressão'),('Doação','uns 10 minutos na cadeira'),('Lanche','e 15 minutos de descanso'))):
    o+=box(g+500,330+k*186,f'<div class="f" style="gap:24px;align-items:flex-start"><div style="font:800 84px/.9 Sora;letter-spacing:-.05em;color:{GO};width:66px">{k+1}</div><div><div style="font:800 48px/1.05 Sora;letter-spacing:-.045em;color:{OF}">{a}</div><div style="font:500 30px/1.4 Poppins;color:{PS};margin-top:8px">{b}</div></div></div>','width:520px')
o+=box(g+500,1076,f'<div style="font:500 30px/1.42 Poppins;color:{PS}">Dá para repetir em 2 meses, no caso deles, ou 3, no caso delas.</div>','width:488px')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'14/06, DIA DO DOADOR DE SANGUE',GO)
o+=box(g+A,250,tit('Comenta aí<br>o seu tipo',OF,112,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">E marca alguém para ir junto.<br>Encontro a dois também conta.</div>'+zp(mt=46,t='Quer cuidar de você também?',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
