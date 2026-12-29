"""Plano de saúde pelo MEI, carrossel de 28/12/2026, em kifer.saude/2026-12/mei-v2. APROVADO.
É a régua de qualidade citada pelo Nick ("ficou muito foda").
Ideia: "Você cuida do negócio. E quem cuida de você?", foto de gente trabalhando com emoção.
O que observar: foto que ocupa a capa inteira e invade o slide 2 na diagonal, título em dois pesos,
documento como componente, barras na proporção do número real, segunda foto no 5, fonte citada no slide.
As duas fotos são do site da Kifer e não estão aqui. Sem elas sai um bloco liso no lugar. A arte pronta está em
kifer.saude/2026-12/mei-v2. A sombra leve dos cartões é de antes de 28/12, hoje a base é lisa, sem sombra."""
import re
import sys, pathlib
raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(raiz / '.claude/skills/artes-instagram/scripts'))
from kit import *
_ic=ic
def ic(n,s,c,peso='bold'): return _ic(n,s,c,peso)
G,CO,T=GO,'#c98a63',TE
CLASSES='.abs{position:absolute}.hand{font-family:Hand;line-height:1.45;white-space:nowrap}b{font-weight:800}'
def lock(c,c2=None,st=''): return f'<div class="abs" style="{st};display:flex;align-items:center;gap:16px">{ks(54,c)}<span style="font:600 33px Sora;letter-spacing:-.03em;color:{c2 or c}">Kifer Saúde</span></div>'
KS=re.sub(r'<\?xml.*?\?>','',(MARCA/'logos/kifer-ks.svg').read_text(encoding='utf8'))
def fundo_foto(nome,st):
    f=pathlib.Path(__file__).with_name(nome)
    return f'<img class="abs" src="{f.as_uri()}" style="{st}">' if f.exists() else f'<div class="abs" style="inset:0;background:#a5683f"></div>'
N,W,H=6,1080,1350; A=92
TE='#872d13';SD='#e6d2ba';CR2='#f2ebe3';DD='#2e1a11';GO='#e9c27a';TX='#4a2a1e';OF='#f7f1ea'
def chao(i,c,extra=''): return f'<div class="abs" style="left:{X(i)}px;top:0;width:{W}px;height:{H}px;background:{c};{extra}"></div>'
def pg(i,c): return f'<div class="abs" style="left:{X(i)}px;top:94px;width:{W-A}px;text-align:right;font:600 23px Sora;letter-spacing:.1em;color:{c}">0{i} / 0{N}</div>'
def eb(t,c): return f'<div style="font:700 25px Sora;letter-spacing:.17em;color:{c}">{t}</div>'
def h(t,c,s=88): return f'<div style="font:800 {s}px/1.03 Sora;letter-spacing:-.058em;color:{c};margin-top:20px">{t}</div>'
def p(t,c,mt=30): return f'<div style="font:400 38px/1.48 Poppins;color:{c};margin-top:{mt}px">{t}</div>'
def col(i,html,top=203,w=896): return f'<div class="abs" style="left:{X(i)+A}px;top:{top}px;width:{w}px">{html}</div>'
b=lambda t,c:f'<span style="font-weight:600;color:{c}">{t}</span>'
def quad(n,bg,c,s=92,r=24): return f'<div style="width:{s}px;height:{s}px;border-radius:{r}px;background:{bg};display:flex;align-items:center;justify-content:center;flex:none">{ic(n,int(s*.58),c,"fill")}</div>'
SH='box-shadow:0 20px 44px rgba(60,28,14,.16)'
def zapc(bg,c1,c2): return f'<div style="margin-top:48px;width:880px;background:{bg};border-radius:28px;padding:30px 34px;display:flex;align-items:center;gap:28px;{SH}"><div style="width:98px;height:98px;border-radius:50%;background:#25a75a;display:flex;align-items:center;justify-content:center;flex:none">{zap(58)}</div><div style="font:600 33px/1.4 Poppins;color:{c1}">Chama a Kifer no WhatsApp<br><span style="font-weight:400;color:{c2}">pelo link da bio.</span></div></div>'
def mao(t,x,y,s,c,r=-4): return f'<div class="abs hand" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c};transform:rotate({r}deg);transform-origin:left">{t}</div>'
def contorno(x,y,w,c,r=0): # KS so em linha, grande e cortado
    t=re.sub(r'fill="#[0-9a-fA-F]{6}"',f'fill="none" stroke="{c}" stroke-width="1.6"',KS)
    return f'<div class="abs" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">'+re.sub(r'<svg ',f'<svg width="{w}" style="display:block;overflow:visible" ',t,count=1)+'</div>'

# fundos
o=chao(2,CR2,'background-image:radial-gradient(rgba(135,45,19,.16) 2.6px,transparent 3px);background-size:46px 46px')
o+=chao(3,TE)+chao(4,SD)+chao(6,f'radial-gradient(circle at 70% 25%,#42201400,#0000),radial-gradient(circle at 72% 22%,#432013,{DD} 62%)')
# sinal de fundo que passa do 3 para o 4
o+=f'<div class="abs" style="left:{X(3)}px;top:0;width:{2*W}px;height:{H}px;overflow:hidden"><div class="abs" style="left:800px;top:870px;font:800 620px/1 Sora;color:rgba(201,138,99,.17);white-space:nowrap;transform:rotate(-8deg)">%</div></div>'

# icone tom sobre tom do 2 para o 3
o+=f'<div class="abs" style="left:{X(3)-250}px;top:1010px;opacity:.20;transform:rotate(-10deg)">{ic("briefcase",460,"#c98a63","fill")}</div>'
# 1 capa, foto que entra no slide 2
o+=f'''<div class="abs" style="left:0;top:0;width:1200px;height:{H}px;overflow:hidden;clip-path:polygon(0 0,1200px 0,1112px 1350px,0 1350px)">
{fundo_foto('negocio.jpg','left:-6px;top:-128px;width:1210px')}
<div class="abs" style="inset:0;background:linear-gradient(rgba(30,14,8,.50),rgba(30,14,8,0) 20%,rgba(30,14,8,0) 42%,rgba(34,16,9,.80) 66%,rgba(34,16,9,.95) 84%,#24110a)"></div></div>'''
o+=f'''<div class="abs" style="left:{A}px;top:96px;background:rgba(247,241,234,.95);border-radius:40px;padding:14px 26px;display:flex;align-items:center;gap:14px;font:700 24px Sora;letter-spacing:.15em;color:{TE}">{ic('storefront',30,TE,'fill')} PLANO DE SAÚDE PARA MEI</div>
<div class="abs" style="left:{A}px;top:800px;width:900px"><div style="font:300 76px/1.05 Sora;letter-spacing:-.05em;color:#f3dcc0">Você cuida do negócio.</div>
<div style="font:800 134px/.98 Sora;letter-spacing:-.062em;color:{OF};margin-top:18px">E quem cuida<br>de <span style="color:{GO}">você?</span></div></div>
<div class="abs" style="left:{A}px;top:1222px;display:flex;align-items:center;gap:14px;font:500 30px Poppins;color:#f3dcc0">arraste {ic('arrow-right',34,GO)}</div>'''

# 2
L=146
o+=pg(2,TE)+f'<div class="abs" style="left:{X(2)+L}px;top:203px;width:850px">'+eb('COMO FUNCIONA',TE)+h('O plano sai pelo CNPJ do MEI',DD)+p(f'É um {b("plano empresarial",DD)}. Entram você, a família e o seu funcionário, se tiver.',TX)+'</div>'
barra=lambda w:f'<div style="width:{w}px;height:20px;border-radius:10px;background:#d9c3a9;margin-top:14px"></div>'
rot=lambda t:f'<div style="font:600 21px Poppins;letter-spacing:.14em;color:#8a6a55">{t}</div>'
o+=f'''<div class="abs" style="left:{X(2)+L}px;top:730px;width:810px;height:430px;border-radius:34px;background:linear-gradient(140deg,#fffdf9,#f3e2cc);transform:rotate(-2.6deg);box-shadow:0 30px 60px rgba(60,28,14,.24)">
<div class="abs" style="left:44px;top:40px;display:flex;align-items:center;gap:18px;font:800 37px Sora;letter-spacing:-.045em;color:{DD}">{quad('storefront',TE,OF,64,18)} SEU MEI</div>
<div class="abs" style="left:44px;top:146px">{rot('CNPJ')}{barra(300)}</div><div class="abs" style="left:462px;top:146px">{rot('ATIVIDADE')}{barra(220)}</div>
<div class="abs" style="left:30px;top:236px;width:384px;border:4px solid {TE};border-radius:22px;padding:20px 24px;background:#fffdfa">{rot('ABERTO HÁ').replace('#8a6a55',TE)}<div style="font:800 41px/1.1 Sora;letter-spacing:-.055em;color:{DD};margin-top:8px;white-space:nowrap">6 meses ou mais</div></div>
<div class="abs" style="left:462px;top:256px">{rot('SITUAÇÃO')}<div style="display:flex;align-items:center;gap:12px;font:800 43px/1.1 Sora;letter-spacing:-.05em;color:{DD};margin-top:8px">{ic('check-circle',44,'#25855a','fill')} Regular</div></div></div>'''
o+=mao('a operadora confere todo ano',X(2)+300,1186,43,TE,-3)

# 3
def linha(n,t,s): return f'<div style="background:#fbf6ef;border-radius:28px;padding:38px 36px;display:flex;align-items:center;gap:32px;margin-top:30px;box-shadow:0 20px 40px rgba(40,10,0,.28)">{quad(n,GO,DD,104,28)}<div><div style="font:800 43px/1.1 Sora;letter-spacing:-.05em;color:{DD}">{t}</div><div style="font:400 32px/1.36 Poppins;color:{TX};margin-top:8px">{s}</div></div></div>'
o+=pg(3,GO)+col(3,eb('O LADO BOM',GO)+h('Por que tanta gente faz pelo MEI',OF)+'<div style="height:44px"></div>'
 +linha('piggy-bank','Mensalidade menor','costuma custar menos que o individual')
 +linha('buildings','Mais opções','de operadoras e de planos para comparar')
 +linha('users-three','Família junto','todo mundo no mesmo contrato'))

# 5 foto de fundo, que entra no 6 na diagonal
o+=f'''<div class="abs" style="left:{X(5)}px;top:0;width:1200px;height:{H}px;overflow:hidden;clip-path:polygon(0 0,1112px 0,1196px 1350px,0 1350px)">
{fundo_foto('mei-office.webp','left:-560px;top:-6px;width:1816px')}
<div class="abs" style="inset:0;background:linear-gradient(rgba(46,26,17,.42),rgba(46,26,17,0) 16%,rgba(46,26,17,0) 45%,rgba(46,26,17,.45))"></div></div>'''
# 4
def bar(t,s,v,w,bg,fc,vc): return f'<div style="margin-top:46px"><div style="font:700 24px Sora;letter-spacing:.13em;color:{TE}">{t}</div><div style="margin-top:14px;width:{w}px;height:146px;border-radius:24px;background:{bg};display:flex;align-items:center;padding-left:30px;box-shadow:0 16px 34px rgba(60,28,14,.16)"><span style="font:800 {74 if w>500 else 62}px Sora;letter-spacing:-.06em;color:{vc}">{v}</span></div><div style="font:400 29px/1.4 Poppins;color:{TX};margin-top:12px">{s}</div></div>'
o+=pg(4,TE)+col(4,eb('PONTO DE ATENÇÃO',TE)+h('O reajuste anual não tem teto',DD)+p(f'No individual, a ANS limita o aumento. No plano do MEI, {b("cada operadora define o seu",DD)}.',TX)
 +'<div style="height:10px"></div>'+bar('PLANO INDIVIDUAL','teto da ANS em 2026','5,11%',int(1050*5.11/13.48),'#fbf6ef',DD,DD)
 +bar('EMPRESARIAL ATÉ 29 VIDAS','média no começo de 2026','13,48%',1050,DD,OF,GO))
o+=f'<div class="abs" style="left:{X(4)+A}px;top:1262px;font:500 21px Poppins;letter-spacing:.03em;color:#7d5c47">Fonte ANS. Média de janeiro e fevereiro de 2026.</div>'

ck=lambda t:f'<div style="display:flex;align-items:center;gap:22px;padding:17px 0;border-top:2px solid #eadccb">{f'<div style="width:50px;height:50px;border-radius:14px;background:{TE};display:flex;align-items:center;justify-content:center;flex:none">{ic("check",30,OF)}</div>'}<div style="font:500 33px/1.3 Poppins;color:{DD}">{t}</div></div>'
o+=pg(5,OF)+f'<div class="abs" style="left:{X(5)+A}px;top:690px;width:896px;border-radius:34px;background:#fbf6ef;padding:42px 46px 26px;box-shadow:0 30px 70px rgba(30,12,4,.40)">{eb("ANTES DE CONTRATAR",TE)}<div style="font:800 62px/1.04 Sora;letter-spacing:-.055em;color:{DD};margin:14px 0 24px">Quatro cuidados</div>'+ck('Baixa no MEI pode cancelar o plano')+ck('CNPJ regular e guias em dia')+ck('Só entra quem tem vínculo com você')+ck('Pode ter carência, veja no contrato')+'</div>'

# 6
o+=contorno(X(6)+330,560,1100,'rgba(201,138,99,.38)',-6)
o+=pg(6,GO)+mao('e no seu caso?',X(6)+150,146,68,GO)+f'<div class="abs" style="left:{X(6)+150}px;top:270px;width:850px">'+h('Individual, adesão ou MEI?',OF,90).replace('margin-top:20px','margin-top:0')+p('A gente compara os três lado a lado, com o preço de hoje e o risco de reajuste.','#f0d9bd')+zapc('#fbf6ef',DD,TX).replace('width:880px','width:836px')+'</div>'
o+=lock(GO,OF,f'left:{X(6)+150}px;top:1218px')

render(__file__,o,N,css=CLASSES)
