"""Carrossel de 23/04/2027, Dia de São Jorge. Quatro dragões do plano de saúde, cada um com cara, truque e ponto fraco. O fogo da capa passa para o slide 2."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
N=6
o=chao(1,DD)+chao(2,SD)+chao(3,TE)+chao(4,GO)+chao(5,CR)+chao(6,DD)
def fogo(x,y,s=1,cs=(RU,CL,GO,OF),rot=0):
    """chama que nasce em 0,0 e vai para a direita"""
    c=''
    for k,(e,cor) in enumerate(zip((1,.78,.54,.28),cs)):
        c+=gt(pa('M0 0C60 -90 150 -60 210 -130C250 -60 330 -110 400 -200C430 -110 520 -120 600 -170C590 -90 660 -60 740 -20C660 10 640 50 670 120C580 80 520 90 470 170C420 90 340 90 270 140C240 70 120 90 0 0Z',cor),f'scale({e})')
    return gt(c,f'translate({x} {y}) rotate({rot}) scale({s})')
def dragao(x,y,s,c,c2,ch,tipo='bravo',pesc=True,fx=1):
    """cabeça de perfil virada para a direita. c corpo, c2 barriga e focinho, ch chifre"""
    q=''
    if pesc:
        q+=tr('M120 900C40 640 60 470 210 330',c,270)+tr('M196 900C120 660 130 520 250 400',c2,92)
        for a,b,r in ((-40,800,-96),(-62,670,-92),(-52,545,-80),(-10,430,-62),(60,330,-46)): q+=gt(poli([(-52,0),(52,0),(0,-88)],ch),f'translate({a} {b}) rotate({r})')
    # chifres e orelha
    q+=pa('M180 170C120 60 10 20 -90 40C-20 70 40 130 90 230Z',ch)+pa('M290 130C260 20 170 -50 70 -70C130 -20 170 50 190 160Z',ch)
    # mandíbula de baixo
    aberta=tipo in('bravo','moeda','sobe')
    q+=gt(pa('M150 300C240 420 420 440 600 400C650 388 650 340 600 336L250 270Z',c)+(pa('M330 318L600 340L590 366L330 352Z',DD) if aberta else ''),f'rotate({16 if aberta else 0} 200 300)')
    # cabeça
    q+=pa('M110 250C90 130 200 80 320 96C400 106 440 160 520 172C620 184 720 190 730 262C736 312 700 330 640 330L330 336C230 340 130 350 110 250Z',c)
    q+=pa('M560 178C650 186 728 200 730 262C736 312 700 330 640 330L520 332C590 300 600 230 560 178Z',c2)+ci(668,238,15,DD)
    if aberta:
        for a in (430,500,570,640): q+=poli([(a,328),(a+46,328),(a+23,382)],OF)
    else: q+=tr('M340 334C450 344 560 344 650 328',DD,10)+poli([(560,330),(600,330),(580,376)],OF)
    # olho
    if tipo=='sono': q+=tr('M300 206C330 236 380 236 408 206',DD,14)
    elif tipo=='velho':
        q+=ci(356,196,66,OF)+ci(356,196,66,'none',f'stroke="{DD}" stroke-width="16"')+ci(372,204,22,DD)+tr('M290 190L170 170',DD,16)+tr('M422 190L470 200',DD,16)
        q+=tr('M286 112C320 88 380 88 410 116',OF,26)+poli([(520,402),(640,398),(612,470),(590,440),(566,520),(546,440)],OF)
    else: q+=ci(350,200,46,OF)+ci(366,206,22,DD)+poli([(280,120),(424,176),(420,206),(276,160)],DD)
    if tipo=='moeda': q+=ci(600,392,66,GO)+ci(600,392,50,'none',f'stroke="{TE}" stroke-width="8"')+tx(600,414,'R$',52,TE)
    return gt(q,f'translate({x} {y}) scale({s*fx} {s})')
# 1
o+=clip(1,g_(ci(200,1180,520,'#3d261a')))
o+=g_(fogo(712,950,1.02))+clip(1,g_(dragao(60,600,1.0,RU,CL,GO,'bravo')))
o+=olho(A,96,'23/04, DIA DE SÃO JORGE',GO)+box(A,142,tit('Os dragões do<br>seu plano',OF,132,800,.98)+f'<div style="font:400 40px/1.35 Poppins;color:{PS};margin-top:22px">e o ponto fraco de cada um</div>','width:930px')
def ficha(i,n,nome,cn,truque,golpe,ct,cs,caixa,ctg,y=172,s=128):
    global o
    g=X(i); o+=olho(g+A,96,f'DRAGÃO {n}',cs)+pg(i,N,cs)
    o+=box(g+A,140,tit(nome,cn,s,800,.98),'width:930px')
    o+=box(g+A,y+140,f'<div style="font:400 38px/1.42 Poppins;color:{ct}">{truque}</div>','width:880px')
    o+=box(g+60,1080,f'<div class="f" style="gap:28px;background:{caixa};border-radius:30px;padding:34px 38px;width:960px">{ic("sword",84,GO)}<div><div style="font:700 25px Sora;letter-spacing:.15em;color:{GO}">PONTO FRACO</div><div style="font:600 36px/1.3 Poppins;color:{ctg};margin-top:8px">{golpe}</div></div></div>')
o+=clip(2,g_(dragao(1080+330,560,.92,TE,CO,DD,'sono',False)+''.join(tx(1080+950+k*44,650-k*62,'z',104-k*22,TE,800) for k in range(3))))
ficha(2,1,'Carência',DD,'Ele dorme em cima da porta. São até 24 horas para urgência, 180 dias para a maioria das coberturas e 300 dias para parto.','Entrar antes de precisar. E perguntar pela redução se já tem plano.',TX,TE,DD,OF)
o+=clip(3,g_(dragao(2160+230,566,1.0,CL,PS,GO,'velho',False)))
ficha(3,2,'Faixa etária',OF,'Fica mais forte a cada aniversário que muda de faixa. São 10 delas, e a última começa aos 59 anos de idade.','Pedir a tabela com todas as idades antes de assinar.','#f3dcc0',GO,DD,OF)
o+=clip(4,g_(fogo(3240+806,860,.5,(RU,CL,OF,OF),-74)+dragao(3240+120,640,.92,TE,RU,DD,'sobe',False)))
ficha(4,3,'Reajuste',DD,'Aparece todo ano. No plano individual, a ANS põe um teto. No coletivo, quem manda é o que está escrito no contrato.','Comparar as opções quando chega o aniversário do contrato.','#4a2a14',TE,DD,OF)
o+=clip(5,g_(dragao(4320+190,566,.98,RU,CL,DD,'moeda',False)))
ficha(5,4,'Coparticipação',DD,'Deixa a mensalidade menor e belisca um pouco a cada consulta ou exame.','Pedir a tabela de valores e saber se existe limite por mês.',TX,TE,DD,OF,164,112)
# 6 a lança
g=X(6); o+=clip(6,g_(tr(f'M{g-40} 1400L{g+930} 770','#4a3022',30)+gt(poli([(-60,0),(0,-34),(150,0),(0,34)],'#4a3022'),f'translate({g+930} 770) rotate(-33)')))
o+=pg(6,N,GO)+olho(g+A,96,'SUA VEZ DE LUTAR',GO)+box(g+A,150,tit('Qual dragão mais te assusta?',OF,132,800,1)+f'<div style="font:400 40px/1.42 Poppins;color:{PS};margin-top:34px">Comenta o número. E marca quem já levou uma mordida dele.</div>','width:896px')
o+=box(g+A,930,zp(mt=0,t='Não enfrenta isso sozinho',s='Chama a Kifer no link da bio.'))+lock(g+A,1180,GO,OF)
render(__file__, o, N)
