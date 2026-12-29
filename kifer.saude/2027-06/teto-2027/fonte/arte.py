"""Carrossel de 16/06/2027, o teto de reajuste da ANS. ESBOÇO. Falta o número oficial de 2027, que a ANS costuma publicar no fim de maio.
Quando sair, preencher TETO (ex. '5,11%', que foi o de 2026) e rodar de novo. Nunca publicar com TETO vazio.
A laje do teto corre do slide 1 ao 3 e acaba no meio do 3, onde ficam os planos que o teto não cobre."""
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "marca").is_dir())
sys.path.insert(0, str(raiz / ".claude/skills/artes-instagram/scripts"))
from kit import *
TETO=''            # só o número oficial da ANS
N=6
o=chao(1,GO)+chao(2,PS)+chao(3,CR)+chao(4,DD)+chao(5,GO)+chao(6,TE)
def em(c,x,y,r=0,s=1): return gt(c,f'translate({x} {y}) rotate({r}) scale({s})')
def ptx(x,y,t,s,c,w=500,a='start',ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{s}" fill="{c}" {ex}>{t}</text>'
def txt(x,y,l,s,c,w=500,lh=1.42,wd=896): return box(x,y,f'<div style="font:{w} {s}px/{lh} Poppins;color:{c}">{l}</div>',f'width:{wd}px')
P1,P2,P3='#8a4a2c','#d99a73','#5a2f1e'
def gente(pele,cab,roupa,calca,braco='cima',saia=False,coque=False):
    B={'cima':('M-70 -330C-120 -370 -130 -430 -120 -500','M70 -330C120 -370 130 -430 120 -500'),'baixo':('M-70 -330C-104 -270 -108 -220 -100 -170','M70 -330C104 -270 108 -220 100 -170')}[braco]
    q=(ci(0,-524,26,cab) if coque else '')+ci(0,-452,50,cab)
    q+=''.join(rt(x-19,-150,38,140,10,calca)+rt(x-(36 if x<0 else 20),-22,56,24,12,DD) for x in(-34,34))
    q+=(pa('M-70 -190L70 -190L92 -84L-92 -84Z',calca) if saia else rt(-62,-200,124,70,14,calca))
    q+=''.join(tr(d,pele,30) for d in B)+rt(-16,-412,32,40,8,pele)+pa('M-40 -376C-14 -360 14 -360 40 -376L84 -356L104 -306L68 -288L68 -178L-68 -178L-68 -288L-104 -306L-84 -356Z',roupa)
    q+=ci(0,-442,43,pele)+pa('M-46 -446C-44 -500 44 -500 46 -446C24 -466 -4 -472 -20 -472C-34 -466 -40 -458 -46 -446Z',cab)+ci(-15,-436,5,DD)+ci(15,-436,5,DD)+tr('M-13 -418C-4 -410 4 -410 13 -418',DD,5)
    return q
# ------------------------------------------------ laje de 1 a 3
FIM=X(3)+470
laje=lambda y:rt(-20,y,FIM+20,150,0,DD)+rt(-20,y+150,FIM+20,26,0,TE)+tr(f'M0 {y+50}L{FIM} {y+50}M0 {y+100}L{FIM} {y+100}'+''.join(f'M{k*120+(60 if l==1 else 0)} {y+l*50}L{k*120+(60 if l==1 else 0)} {y+l*50+50}' for l in range(3) for k in range(int(FIM/120)+1) if k*120+60<FIM),'#4a2a1c',6)+rt(FIM-10,y-14,26,204,0,TE)
o+=g_(laje(560))
# ------------------------------------------------ 1 capa
o+=box(A,120,tit('Saiu o teto',DD,104,300,1.0,'-.05em')+tit('de 2027',TE,196,800,.96,'-.06em'),'width:960px')
o+=clip(1,g_(''.join(tr(f'M{x} 470L{x} 560',DD,12) for x in())+em(rt(-250,-90,500,180,24,OF)+rt(-228,-68,456,136,12,'none',f'stroke="{GO}" stroke-width="6"')+(tx(0,42,TETO,122,TE,800,ls='-.05em') if TETO else ptx(0,16,'falta o número da ANS',36,CO,600,'middle')),540,640,-3)))
o+=clip(1,g_(rt(0,1270,1080,80,0,'#d9ac50')+em(gente(P1,DD,TE,DD,'cima',True),290,1280,0,.92)+em(gente(P2,'#6b2d17',OF,TE,'cima'),790,1280,0,.92)))
o+=box(410,960,f'<div style="font:800 46px/1.1 Sora;letter-spacing:-.04em;color:{DD};text-align:center">Você está embaixo dele?</div>','width:260px')
# ------------------------------------------------ 2 quem esta embaixo
g=X(2)
o+=pg(2,N,TE)+olho(g+A,98,'EMBAIXO DO TETO',TE)+box(g+A,146,tit('Plano individual<br>ou familiar',DD,108,800,1.0,'-.055em'),'width:940px')
o+=txt(g+A,400,'Contratado depois de janeiro de 1999,<br>ou adaptado à lei nova.',36,DD)
o+=clip(2,g_(rt(g,1270,1080,80,0,'#dfb5a5')+em(gente(P2,DD,TE,DD,'baixo',False,True),g+230,1280,0,.84)+em(gente(P1,DD,GO,TE,'baixo'),g+420,1280,0,.84)+em(gente(P1,DD,OF,RU,'baixo',True,True),g+590,1280,0,.56)))
o+=txt(g+700,830,f'<b style="color:{TE}">A operadora não pode passar</b> do número da ANS. E só reajusta no mês de aniversário do contrato.',31,DD,lh=1.4,wd=300)
# ------------------------------------------------ 3 quem fica de fora
g=X(3)
o+=pg(3,N,TE)+olho(g+A,98,'DO LADO DE FORA',TE)+box(g+A,146,tit('Empresarial<br>e por adesão',DD,116,800,.99,'-.055em'),'width:940px')
def nuvem(x,y,s,c): return em(ci(-70,0,46,c)+ci(-14,-26,64,c)+ci(56,-4,50,c)+rt(-112,-2,216,48,24,c),x,y,0,s)
o+=clip(3,g_(rt(g,1270,1080,80,0,SD)+nuvem(g+800,560,1.15,SD)+''.join(tr(f'M{g+x} {y}L{g+x-16} {y+48}',CL,10) for x,y in((730,650),(800,680),(870,646),(700,740),(770,770),(850,750),(930,720),(960,640)))))
o+=clip(3,g_(em(rt(-66,-210,132,210,10,TE)+''.join(rt(x,y,34,34,4,GO) for x in(-46,12) for y in(-186,-134))+rt(-20,-60,40,60,4,DD),g+200,1272,0,1.25)+em(gente(P3,DD,CL,DD,'baixo'),g+846,1280,0,.84)))
o+=txt(g+326,850,'Aqui o teto da ANS<br><b style="color:'+TE+'">não vale</b>. O reajuste é<br>da operadora, e pode<br>vir maior.',33,DD,wd=400)
# ------------------------------------------------ 4 como funciona no coletivo
g=X(4)
o+=pg(4,N,GO)+olho(g+A,98,'NO PLANO DE EMPRESA',GO)+box(g+A,146,tit('Depende de<br>quantos vocês são',OF,100,800,1.02,'-.055em'),'width:940px')
def bon(x,y,s,c): return em(ci(0,-54,26,c)+pa('M-42 40C-42 -14 42 -14 42 40Z',c),x,y,0,s)
def painel(y,cor,ct,a,b,gr): return rt(g+A,y,896,400,40,cor)+gr+box_svg(a,b,y,ct)
def box_svg(a,b,y,ct): return tx(g+A+48,y+92,a,60,ct,800,'start','-.05em')+''.join(ptx(g+A+48,y+150+k*46,l,33,ct,500) for k,l in enumerate(b))
g1=''.join(bon(g+A+88+k*58,820+0,.8,(TE,RU,DD)[k//4%3]) for k in range(14))
g2=''.join(bon(g+A+88+k*58,1238,.8,(GO,CL,PS)[k%3]) for k in range(14))
o+=clip(4,g_(painel(462,GO,DD,'Até 29 pessoas',('A operadora junta os contratos pequenos','e aplica o mesmo percentual em todos.'),g1)+painel(884,TE,OF,'30 ou mais',('A empresa negocia o percentual','com a operadora, todo ano.'),g2)))
# ------------------------------------------------ 5 confere
g=X(5)
o+=pg(5,N,TE)+olho(g+A,98,'VEIO ALTO?',TE)+box(g+A,146,tit('Confere antes<br>de pagar',DD,116,800,.99,'-.055em'),'width:940px')
bol=rt(-230,-330,460,700,16,OF)+rt(-230,-330,460,96,16,TE)+rt(-230,-270,460,36,0,TE)+tx(0,-268,'BOLETO',44,GO,700,ls='.12em')+ptx(-190,-176,'mensalidade',28,TX,500)+rt(-190,-156,250,54,8,SD)+ptx(-190,-72,'reajuste',28,TX,500)+rt(-190,-24,250,150,14,PS)+tx(-65,70,'+ ? %',60,TE,800,ls='-.03em')+''.join(rt(-190+x,230,w,96,0,DD) for x,w in((0,10),(18,5),(30,14),(52,6),(66,6),(80,16),(106,5),(120,10),(138,5),(150,18),(178,6),(192,10),(210,5),(224,14),(248,6),(262,18),(290,5),(304,10),(322,6),(336,14),(360,8)))
o+=clip(5,g_(em(bol,g+300,820,-4)+em(f'<circle cx="0" cy="0" r="104" fill="none" stroke="{DD}" stroke-width="24"/>'+tr('M76 76L176 176',DD,34),g+240,874)))
for k,(a,b) in enumerate((('É o mês certo?','só no aniversário<br>do contrato'),('Mudou de faixa?','a idade também<br>reajusta'),('Peça o cálculo','a operadora tem 10 dias<br>para explicar'))):
    o+=box(g+600,490+k*216,f'<div style="font:800 45px/1.08 Sora;letter-spacing:-.05em;color:{TE}">{a}</div><div style="font:500 31px/1.38 Poppins;color:{DD};margin-top:10px">{b}</div>','width:400px')
# ------------------------------------------------ 6 fechamento
g=X(6)
o+=clip(6,kslinha(g+430,560,900,'#a4593f',0,1.3))
o+=pg(6,N,GO)+olho(g+A,204,'ANTES DE CANCELAR',GO)
o+=box(g+A,250,tit('Quanto subiu<br>o seu?',OF,112,800,1.05,'-.045em')+f'<div style="font:400 40px/1.45 Poppins;color:#f3dcc0;margin-top:34px">Conta aqui se veio dentro do teto<br>ou se deu um susto.</div>'+zp(mt=46,t='A gente compara o seu com outros',s='Chama a Kifer, link na bio.'),'width:896px')
o+=lock(g+A,1212,GO,OF)
render(__file__, o, N)
