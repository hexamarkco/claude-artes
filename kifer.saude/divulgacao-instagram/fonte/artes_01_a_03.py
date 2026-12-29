import base64, sys, os
from weasyprint import HTML
import fitz
from PIL import Image

# Gerador das artes de status (1080x1920) chamando para o Instagram @kifer.saude
# Artes 01 a 03, de 23/12/2026. Uso: python3 artes_01_a_03.py [a|b|c|a2|all]
# Pede: pip install weasyprint pymupdf pillow
import pathlib, tempfile
AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = next(p for p in AQUI.parents if (p / 'marca').is_dir())
D = str(AQUI.parent)
S = str(AQUI / 'icones')
A = str(RAIZ / 'marca/fontes')
L = str(RAIZ / 'marca/logos')
TMP = tempfile.mkdtemp()

TERRA = '#842A12'; DARK = '#2A180C'; CREAM = '#F6F0E4'; SAND = '#E4D2BA'
MUST = '#E4BA72'; BROWN = '#7B6B5E'; PAPER = '#FCF9F3'; SHADOW = '#5A1C0B'; DEEP = '#6E220E'

def b64(data, mime):
    return f'data:{mime};base64,' + base64.b64encode(data).decode()

def icon(name, color):
    s = open(f'{S}/{name}.svg').read().replace('fill="currentColor"', f'fill="{color}"')
    return b64(s.encode(), 'image/svg+xml')

CAPAS = ['preexistente', 'limao', 'case-revisao', 'faixa-etaria', 'ferias', 'acomodacao', 'coparticipacao', 'missao', 'compra-de-carencia']
def thumb(i):
    return f'file://{RAIZ}/kifer.saude/2026-12/{CAPAS[i - 1]}/01.jpg'

# Glifo oficial do Instagram (degradê da marca)
IG = b64(b'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<defs><radialGradient id="g" cx="0.28" cy="1.05" r="1.25">
<stop offset="0" stop-color="#FFDD55"/><stop offset="0.12" stop-color="#FFDD55"/>
<stop offset="0.48" stop-color="#FF543E"/><stop offset="0.78" stop-color="#C837AB"/><stop offset="1" stop-color="#5B4FE0"/>
</radialGradient></defs>
<rect width="100" height="100" rx="24" fill="url(#g)"/>
<rect x="20" y="20" width="60" height="60" rx="18" fill="none" stroke="#fff" stroke-width="7"/>
<circle cx="50" cy="50" r="14.5" fill="none" stroke="#fff" stroke-width="7"/>
<circle cx="68.5" cy="31.5" r="4.6" fill="#fff"/></svg>''', 'image/svg+xml')


# Glifo do Instagram em cor chapada da marca (formato oficial, sem o degradê colorido)
def ig_flat(bg, fg):
    return b64(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<rect width="100" height="100" rx="24" fill="{bg}"/>
<rect x="20" y="20" width="60" height="60" rx="18" fill="none" stroke="{fg}" stroke-width="7"/>
<circle cx="50" cy="50" r="14.5" fill="none" stroke="{fg}" stroke-width="7"/>
<circle cx="68.5" cy="31.5" r="4.6" fill="{fg}"/></svg>'''.encode(), 'image/svg+xml')


# Glifo oficial do Instagram sem o quadrado de fundo (bg=None) ou dentro de um círculo
def ig_glyph(fg, bg=None):
    base = f'<circle cx="50" cy="50" r="50" fill="{bg}"/>' if bg else ''
    k = 0.56 if bg else 1.0
    t = 50 - 50*k
    return b64(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{base}
<g transform="translate({t} {t}) scale({k})">
<rect x="6" y="6" width="88" height="88" rx="26" fill="none" stroke="{fg}" stroke-width="9"/>
<circle cx="50" cy="50" r="21" fill="none" stroke="{fg}" stroke-width="9"/>
<circle cx="74" cy="26" r="6" fill="{fg}"/></g></svg>'''.encode(), 'image/svg+xml')

# Anel de story do Instagram
RING = b64(b'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<defs><linearGradient id="r" x1="0" y1="1" x2="1" y2="0">
<stop offset="0" stop-color="#FEC053"/><stop offset="0.5" stop-color="#F2203E"/><stop offset="1" stop-color="#B5179E"/></linearGradient></defs>
<circle cx="50" cy="50" r="47" fill="none" stroke="url(#r)" stroke-width="5"/></svg>''', 'image/svg+xml')

def dots(color, size=36, r=2.2):
    return b64(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}"><circle cx="{size/2}" cy="{size/2}" r="{r}" fill="{color}"/></svg>'.encode(), 'image/svg+xml')

FONTS = f'''
@font-face {{ font-family: Sora; font-weight: 600; src: url(file://{A}/Sora-600.ttf); }}
@font-face {{ font-family: Sora; font-weight: 700; src: url(file://{A}/Sora-700.ttf); }}
@font-face {{ font-family: Sora; font-weight: 800; src: url(file://{A}/Sora-800.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 400; src: url(file://{A}/Poppins-400.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 500; src: url(file://{A}/Poppins-500.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 600; src: url(file://{A}/Poppins-600.ttf); }}
@font-face {{ font-family: Hand; src: url(file://{A}/HomemadeApple-Regular.ttf); }}
@page {{ size: 1080px 1920px; margin: 0; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; position: relative; overflow: hidden; font-family: Poppins; }}
.abs {{ position: absolute; }}
'''

# ---------------------------------------------------------------- A
def art_a(frase='post novo toda semana, segue lá', tam=46, botoes=True):
    # sem os botões, a grade sobe e as capas aparecem quase inteiras
    sobe = '' if botoes else '.btns{display:none}.tabs{top:480px!important}.grid{top:552px!important}'
    grid = ''.join(f'<div class="t"><img src="{thumb(i)}"></div>' for i in range(1, 10))
    if not botoes:      # posição fixa, para a segunda fileira de capas também aparecer
        grid = ''.join(f'<div class="t" style="float:none;position:absolute;left:{(i - 1) % 3 * 246}px;top:{(i - 1) // 3 * 327}px"><img src="{thumb(i)}"></div>' for i in range(1, 7))
    return f'''<!doctype html><html><head><style>{FONTS}
body {{ background: {TERRA}; }}
.ks {{ width: 1500px; left: 430px; top: -420px; transform: rotate(-16deg); opacity: .45; }}
.eyebrow {{ left: 84px; top: 140px; height: 64px; width: 470px; border-radius: 32px; background: {DEEP}; }}
.eyebrow img {{ position: absolute; left: 24px; top: 15px; width: 34px; height: 34px; }}
.eyebrow span {{ position: absolute; left: 74px; top: 0; line-height: 64px; white-space: nowrap; font-family: Sora; font-weight: 700; font-size: 23px; letter-spacing: 4.5px; color: {MUST}; }}
h1 {{ left: 80px; top: 246px; width: 940px; font-family: Sora; font-weight: 800; font-size: 116px; line-height: 1.0; letter-spacing: -5px; color: {CREAM}; }}
h1 em {{ font-style: normal; color: {MUST}; }}
.hand {{ left: 92px; top: 612px; font-family: Hand; font-size: 46px; color: {CREAM}; transform: rotate(-4deg); }}
.arrow {{ left: 640px; top: 660px; width: 120px; transform: rotate(10deg); }}

.phone {{ left: 170px; top: 740px; width: 780px; height: 1500px; border-radius: 96px; background: #1B0F07; padding: 22px; transform: rotate(-5deg); }}
.screen {{ width: 736px; height: 1456px; border-radius: 76px; background: #FFFFFF; overflow: hidden; position: relative; }}
.island {{ position: absolute; left: 288px; top: 22px; width: 160px; height: 44px; border-radius: 22px; background: #1B0F07; }}
.sb {{ position: absolute; left: 70px; top: 26px; font-family: Poppins; font-weight: 600; font-size: 26px; color: #111; }}
.nav {{ position: absolute; left: 36px; top: 98px; width: 664px; height: 50px; }}
.nav img {{ width: 40px; height: 40px; }}
.nav .u {{ position: absolute; left: 66px; top: -2px; font-family: Sora; font-weight: 700; font-size: 34px; color: #111; letter-spacing: -.5px; }}
.nav .r {{ position: absolute; right: 0; top: 0; }}
.av {{ position: absolute; left: 36px; top: 184px; width: 176px; height: 176px; }}
.av .ring {{ position: absolute; left: 0; top: 0; width: 176px; height: 176px; }}
.av .in {{ position: absolute; left: 12px; top: 12px; width: 152px; height: 152px; border-radius: 76px; background: {TERRA}; border: 5px solid #fff; }}
.av .in img {{ position: absolute; left: 28px; top: 36px; width: 86px; }}
.nm {{ position: absolute; left: 244px; top: 212px; white-space: nowrap; font-family: Sora; font-weight: 700; font-size: 36px; color: #111; letter-spacing: -.8px; }}
.ct {{ position: absolute; left: 244px; top: 264px; white-space: nowrap; font-size: 24px; color: #737373; }}
.bio {{ position: absolute; left: 36px; top: 384px; width: 660px; font-size: 25px; line-height: 1.45; color: #111; }}
.bio b {{ font-weight: 600; }}
.btns {{ position: absolute; left: 36px; top: 486px; width: 664px; height: 74px; }}
.b1 {{ position: absolute; left: 0; top: 0; width: 326px; height: 74px; border-radius: 18px; background: {TERRA}; color: #fff; font-family: Sora; font-weight: 700; font-size: 28px; text-align: center; line-height: 74px; }}
.b2 {{ position: absolute; left: 338px; top: 0; width: 326px; height: 74px; border-radius: 18px; background: #EFEFEF; color: #111; font-family: Sora; font-weight: 700; font-size: 28px; text-align: center; line-height: 74px; }}
.tap {{ position: absolute; left: 222px; top: 498px; width: 84px; height: 84px; border-radius: 42px; background: rgba(255,255,255,.35); border: 4px solid rgba(255,255,255,.85); }}
.tabs {{ position: absolute; left: 0; top: 584px; width: 736px; height: 70px; border-bottom: 1px solid #DBDBDB; }}
.tabs .on {{ position: absolute; left: 0; top: 0; width: 245px; height: 70px; border-bottom: 4px solid #111; }}
.tabs img {{ position: absolute; top: 14px; width: 40px; height: 40px; }}
.grid {{ position: absolute; left: 0; top: 656px; width: 740px; }}
.t {{ float: left; width: 244px; height: 325px; margin: 0 2px 2px 0; overflow: hidden; }}
.t img {{ width: 244px; height: 325px; object-fit: cover; }}

{sobe}
.stick {{ left: 96px; top: 1660px; width: 888px; height: 214px; border-radius: 40px; background: {PAPER}; transform: rotate(3deg); }}
.stshadow {{ left: 108px; top: 1678px; width: 876px; height: 214px; border-radius: 40px; background: {SHADOW}; transform: rotate(3deg); }}
.stick .lg {{ position: absolute; left: 50px; top: 52px; width: 112px; height: 112px; }}
.stick .k {{ position: absolute; left: 200px; top: 38px; font-family: Sora; font-weight: 700; font-size: 27px; letter-spacing: 4px; color: {BROWN}; }}
.stick .h {{ position: absolute; left: 196px; top: 78px; font-family: Sora; font-weight: 800; font-size: 82px; letter-spacing: -3.5px; color: {TERRA}; }}
</style></head><body>
<img class="abs ks" src="file://{L}/ks-rust-tone.png">
<div class="abs eyebrow"><img src="{icon('heart-fill', MUST)}"><span>CONTEÚDO EDUCATIVO</span></div>
<h1 class="abs">Plano de<br>saúde sem<br><em>letra miúda.</em></h1>
<div class="abs hand" style="font-size:{tam}px">{frase}</div>

<div class="abs phone"><div class="screen">
  <div class="island"></div><div class="sb">9:41</div>
  <div class="nav"><img src="{icon('caret-left-bold', '#111')}"><div class="u">kifer.saude</div><img class="r" src="{icon('dots-three-bold', '#111')}"></div>
  <div class="av"><img class="ring" src="{RING}"><div class="in"><img src="file://{L}/ks-cream.png"></div></div>
  <div class="nm">Kifer Saúde</div>
  <div class="ct">Corretora de planos de saúde</div>
  <div class="bio">Plano de saúde explicado <b>sem complicação</b><br>Rio de Janeiro e Baixada</div>
  <div class="btns"><div class="b1">Seguir</div><div class="b2">Mensagem</div></div>
  <div class="tabs"><div class="on"></div>
    <img style="left:102px" src="{icon('grid-four-fill', '#111')}">
    <img style="left:348px" src="{icon('house-bold', '#9A9A9A')}">
    <img style="left:594px" src="{icon('user-circle-bold', '#9A9A9A')}"></div>
  <div class="grid">{grid}</div>
</div></div>

<div class="abs stshadow"></div>
<div class="abs stick"><img class="lg" src="{ig_glyph(TERRA)}"><div class="k">ME SEGUE NO INSTAGRAM</div><div class="h">@kifer.saude</div></div>
</body></html>'''

# ---------------------------------------------------------------- B
SUG = [
    ('cobre ', 'doença preexistente?'),
    ('o que é ', 'carência?'),
    ('', 'coparticipação vale a pena?'),
    ('plano de saúde ', 'sobe com a idade?'),
    ('', 'enfermaria ou apartamento?'),
    ('meu plano ', 'vale fora do Rio?'),
]
def art_b():
    rows = ''.join(f'''<div class="row"><img class="mg" src="{icon('magnifying-glass-bold', '#A89A8C')}"><div class="q">{a}<b>{b}</b></div><img class="go" src="{icon('arrow-up-left-bold', '#BCAE9F')}"></div>''' for a, b in SUG)
    return f'''<!doctype html><html><head><style>{FONTS}
body {{ background: {CREAM} url({dots(SAND)}); }}
.ks {{ width: 1700px; left: 260px; top: -520px; transform: rotate(-22deg); opacity: .07; }}
.band {{ left: 0; top: 1300px; width: 1080px; height: 620px; background: {TERRA}; overflow: hidden; }}
.band .ks2 {{ position: absolute; width: 1500px; left: -380px; top: -260px; transform: rotate(14deg); opacity: .5; }}
.eyebrow {{ left: 84px; top: 150px; font-family: Sora; font-weight: 700; font-size: 24px; letter-spacing: 5px; color: {TERRA}; }}
h1 {{ left: 80px; top: 200px; width: 940px; font-family: Sora; font-weight: 800; font-size: 96px; line-height: 1.02; letter-spacing: -4px; color: {DARK}; }}
h1 em {{ font-style: normal; color: {TERRA}; }}
.shadow {{ left: 92px; top: 510px; width: 896px; height: 900px; border-radius: 48px; background: {SAND}; }}
.card {{ left: 80px; top: 494px; width: 920px; height: 900px; border-radius: 48px; background: #FFFFFF; padding: 36px; }}
.bar {{ height: 108px; border-radius: 54px; background: {CREAM}; border: 3px solid {TERRA}; position: relative; }}
.bar .mg {{ position: absolute; left: 34px; top: 30px; width: 44px; height: 44px; }}
.bar .tx {{ position: absolute; left: 100px; top: 24px; font-family: Sora; font-weight: 600; font-size: 40px; color: {DARK}; letter-spacing: -1px; }}
.bar .caret {{ display: inline-block; width: 5px; height: 50px; background: {TERRA}; vertical-align: -9px; margin-left: 6px; }}
.row {{ position: relative; height: 118px; border-bottom: 2px solid #F1E9DD; }}
.row:last-child {{ border-bottom: 0; }}
.row .mg {{ position: absolute; left: 34px; top: 41px; width: 38px; height: 38px; }}
.row .q {{ position: absolute; left: 100px; top: 36px; width: 680px; font-size: 33px; color: {BROWN}; white-space: nowrap; }}
.row .q b {{ font-weight: 600; color: {DARK}; }}
.row .go {{ position: absolute; right: 30px; top: 42px; width: 36px; height: 36px; }}
.hand {{ left: 96px; top: 1470px; font-family: Hand; font-size: 50px; color: {MUST}; transform: rotate(-4deg); }}
.ans {{ left: 80px; top: 1576px; width: 920px; font-family: Sora; font-weight: 700; font-size: 46px; line-height: 1.2; color: {CREAM}; letter-spacing: -1.2px; }}
.handle {{ left: 80px; top: 1712px; width: 920px; height: 150px; border-radius: 75px; background: {CREAM}; }}
.handle img {{ position: absolute; left: 22px; top: 22px; width: 106px; height: 106px; }}
.handle span {{ position: absolute; left: 150px; top: 26px; font-family: Sora; font-weight: 800; font-size: 76px; letter-spacing: -3px; color: {TERRA}; }}
.handle .ar {{ position: absolute; right: 22px; top: 22px; width: 106px; height: 106px; border-radius: 53px; background: {TERRA}; }}
.handle .ar img {{ left: 29px; top: 29px; width: 48px; height: 48px; }}
</style></head><body>
<img class="abs ks" src="file://{L}/ks-rust.png">
<div class="abs band"><img class="ks2" src="file://{L}/ks-rust-tone.png"></div>
<div class="abs eyebrow">PERGUNTAS QUE TODO MUNDO FAZ</div>
<h1 class="abs">Você também já<br><em>pesquisou isso?</em></h1>
<div class="abs shadow"></div>
<div class="abs card">
  <div class="bar"><img class="mg" src="{icon('magnifying-glass-bold', TERRA)}"><div class="tx">plano de saúde<span class="caret"></span></div></div>
  {rows}
</div>
<div class="abs hand">sem enrolação</div>
<div class="abs ans">A resposta de cada uma está no Instagram da Kifer</div>
<div class="abs handle"><img src="{ig_glyph(CREAM, TERRA)}"><span>@kifer.saude</span><div class="ar"><img src="{icon('arrow-right-bold', CREAM)}"></div></div>
</body></html>'''

# ---------------------------------------------------------------- C
def art_c():
    return f'''<!doctype html><html><head><style>{FONTS}
body {{ background: {DARK}; }}
.ks {{ width: 2000px; left: -260px; top: 640px; transform: rotate(-12deg); opacity: .06; }}
.glow {{ left: 590px; top: -260px; width: 820px; height: 820px; border-radius: 410px; background: {TERRA}; opacity: .55; }}
.eyebrow {{ left: 84px; top: 160px; font-family: Sora; font-weight: 700; font-size: 24px; letter-spacing: 5px; color: {MUST}; }}
.q {{ left: 80px; top: 214px; width: 920px; font-family: Sora; font-weight: 800; font-size: 120px; line-height: .98; letter-spacing: -5.5px; color: {CREAM}; }}
.q em {{ font-style: normal; color: {MUST}; }}
.poll {{ left: 120px; top: 760px; width: 840px; border-radius: 44px; background: #FFFFFF; padding: 46px 44px 44px 44px; transform: rotate(-3deg); }}
.pshadow {{ left: 134px; top: 782px; width: 830px; height: 592px; border-radius: 44px; background: {TERRA}; transform: rotate(-3deg); }}
.poll .t {{ font-family: Sora; font-weight: 700; font-size: 40px; color: #111; text-align: center; letter-spacing: -1px; margin-bottom: 34px; }}
.opt {{ height: 118px; border-radius: 30px; border: 3px solid #E4E0DB; margin-top: 20px; position: relative; font-family: Sora; font-weight: 700; font-size: 38px; color: #111; line-height: 112px; padding-left: 40px; }}
.opt.on {{ background: {CREAM}; border-color: {TERRA}; color: {TERRA}; }}
.opt.on img {{ position: absolute; right: 30px; top: 32px; width: 50px; height: 50px; }}
.tap {{ position: absolute; right: 120px; top: 30px; width: 96px; height: 96px; border-radius: 48px; background: rgba(132,42,18,.16); border: 4px solid rgba(132,42,18,.55); }}
.hand {{ left: 110px; top: 1430px; font-family: Hand; font-size: 50px; color: {MUST}; transform: rotate(-4deg); }}
.txt {{ left: 80px; top: 1540px; width: 920px; font-size: 40px; line-height: 1.4; color: {SAND}; }}
.txt b {{ font-weight: 600; color: {CREAM}; }}
.handle {{ left: 80px; top: 1690px; }}
.handle img {{ width: 104px; height: 104px; vertical-align: middle; }}
.handle span {{ display: inline-block; vertical-align: middle; margin-left: 28px; font-family: Sora; font-weight: 800; font-size: 92px; letter-spacing: -4px; color: {CREAM}; }}
.line {{ left: 80px; top: 1850px; width: 920px; height: 4px; background: {TERRA}; }}
</style></head><body>
<div class="abs glow"></div>
<img class="abs ks" src="file://{L}/ks-cream.png">
<div class="abs eyebrow">TESTE RÁPIDO</div>
<div class="abs q">Você sabe<br>explicar o que<br>é <em>carência?</em></div>
<div class="abs pshadow"></div>
<div class="abs poll">
  <div class="t">Responde aí</div>
  <div class="opt">Sei, de cor</div>
  <div class="opt on">Mais ou menos<img src="{icon('check-circle-fill', TERRA)}"></div>
  <div class="opt">Nunca entendi</div>
</div>
<div class="abs hand">tudo bem, a gente explica</div>
<div class="abs txt">Carência, coparticipação, reajuste e mais,<br><b>tudo explicado do jeito simples.</b></div>
<div class="abs handle"><img src="{ig_glyph(CREAM)}"><span>@kifer.saude</span></div>
<div class="abs line"></div>
</body></html>'''

def render(key, html, name):
    open(f'{TMP}/{name}.html', 'w').write(html)
    HTML(string=html, base_url=TMP).write_pdf(f'{TMP}/{name}.pdf')
    doc = fitz.open(f'{TMP}/{name}.pdf')
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(2160/810, 2160/810), alpha=False)
    pix.save(f'{TMP}/{name}@2x.png')
    im = Image.open(f'{TMP}/{name}@2x.png').convert('RGB').resize((1080, 1920), Image.LANCZOS)
    im.save(f'{D}/{name}.png')
    print(name, doc[0].rect, im.size)

ARTS = {'a': (art_a, '01-perfil'), 'b': (art_b, '02-pesquisa'), 'c': (art_c, '03-enquete'),
        'a2': (lambda: art_a('post novo segunda, quarta e sexta', 44, False), '01-perfil-v2')}   # versão de 29/12/2026, com os dias dos posts
which = sys.argv[1] if len(sys.argv) > 1 else 'all'
for k, (fn, name) in ARTS.items():
    if which in ('all', k):
        render(k, fn(), name)
