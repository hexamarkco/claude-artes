import base64, os, sys
from marca_kifer import A, B, AQUI, RAIZ, icones
import shutil
icones('fill', ['phone', 'seal-check', 'user-plus']); shutil.copy(RAIZ / 'marca/logos/whatsapp.svg', B)
from weasyprint import HTML
import fitz
from PIL import Image

OUT = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/01.png'

def svg(name, color):
    s = open(f'{B}/{name}.svg').read()
    head, rest = s.split('>', 1)
    head = head.replace('fill="currentColor"', '')
    head = head.replace('<svg ', f'<svg fill="{color}" ', 1)
    return 'data:image/svg+xml;base64,' + base64.b64encode((head + '>' + rest).encode()).decode()

ZAP = os.environ.get('KIFER_ZAP', '(21) 00000-0000')   # o telefone fica fora do código
TERRA = '#842A12'; DARK = '#2A180C'; CREAM = '#F6F0E4'; SAND = '#E4D2BA'
MUST = '#E4BA72'; BROWN = '#7B6B5E'; PAPER = '#FCF9F3'; SHADOW = '#5A1C0B'

dots = ('data:image/svg+xml;base64,' + base64.b64encode(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36"><circle cx="18" cy="18" r="2.2" fill="{SAND}"/></svg>'.encode()).decode())

html = f'''<!doctype html><html><head><style>
@font-face {{ font-family: Sora; font-weight: 600; src: url(file://{A}/Sora-600.ttf); }}
@font-face {{ font-family: Sora; font-weight: 700; src: url(file://{A}/Sora-700.ttf); }}
@font-face {{ font-family: Sora; font-weight: 800; src: url(file://{A}/Sora-800.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 400; src: url(file://{A}/Poppins-400.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 500; src: url(file://{A}/Poppins-500.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 600; src: url(file://{A}/Poppins-600.ttf); }}
@font-face {{ font-family: Hand; src: url(file://{B}/HomemadeApple-Regular.ttf); }}
@page {{ size: 1080px 1920px; margin: 0; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; position: relative; overflow: hidden; background: {CREAM}; font-family: Poppins; }}
.abs {{ position: absolute; }}
.top {{ left: 0; top: 0; width: 1080px; height: 1150px; background: {TERRA}; overflow: hidden; }}
.bottom {{ left: 0; top: 1150px; width: 1080px; height: 770px; background-image: url({dots}); }}
.ks {{ width: 1700px; left: 180px; top: -330px; transform: rotate(-14deg); opacity: .55; }}
.ks2 {{ width: 1150px; left: 560px; top: 1480px; transform: rotate(-20deg); opacity: .07; }}
.eyebrow {{ left: 80px; top: 250px; }}
.eyebrow .sq {{ display: inline-block; width: 76px; height: 76px; border-radius: 22px; background: {CREAM}; vertical-align: middle; position: relative; }}
.eyebrow .sq img {{ position: absolute; left: 18px; top: 18px; width: 40px; height: 40px; }}
.eyebrow span {{ display: inline-block; vertical-align: middle; margin-left: 22px; font-family: Sora; font-weight: 700; font-size: 25px; letter-spacing: 5px; color: {MUST}; }}
h1 {{ left: 76px; top: 370px; width: 940px; font-family: Sora; font-weight: 800; font-size: 122px; line-height: 1.0; letter-spacing: -5px; color: {CREAM}; }}
h1 em {{ font-style: normal; color: {MUST}; }}
.hand {{ left: 96px; top: 772px; font-family: Hand; font-size: 58px; color: {MUST}; transform: rotate(-4deg); }}
.shadow {{ left: 92px; top: 918px; width: 896px; height: 560px; border-radius: 54px; background: {SHADOW}; opacity: .9; }}
.card {{ left: 80px; top: 900px; width: 920px; height: 560px; border-radius: 54px; background: {PAPER}; padding: 54px 60px 0 60px; }}
.avatar {{ position: absolute; left: 60px; top: 54px; width: 132px; height: 132px; border-radius: 66px; background: {TERRA}; }}
.avatar img {{ position: absolute; left: 22px; top: 30px; width: 88px; }}
.who {{ position: absolute; left: 222px; top: 66px; }}
.name {{ font-family: Sora; font-weight: 700; font-size: 50px; letter-spacing: -1.5px; color: {DARK}; }}
.name img {{ width: 44px; height: 44px; vertical-align: -6px; margin-left: 8px; }}
.role {{ font-size: 27px; color: {BROWN}; margin-top: 4px; }}
.line {{ position: absolute; left: 60px; top: 222px; width: 800px; height: 3px; background: #EDE3D3; }}
.label {{ position: absolute; left: 60px; top: 254px; font-family: Sora; font-weight: 700; font-size: 22px; letter-spacing: 5px; color: {BROWN}; }}
.num {{ position: absolute; left: 56px; top: 286px; font-family: Sora; font-weight: 800; font-size: 96px; letter-spacing: -3px; color: {TERRA}; }}
.btns {{ position: absolute; left: 60px; top: 420px; width: 800px; }}
.btn {{ display: inline-block; width: 232px; height: 96px; border-radius: 48px; margin-right: 18px; position: relative; vertical-align: top; }}
.btn:last-child {{ margin-right: 0; }}
.btn img {{ position: absolute; left: 30px; top: 26px; width: 44px; height: 44px; }}
.btn span {{ position: absolute; left: 88px; top: 26px; font-family: Sora; font-weight: 700; font-size: 29px; line-height: 44px; }}
.wa {{ background: #25D366; width: 300px; }} .wa span {{ color: #fff; }}
.call {{ background: {TERRA}; }} .call span {{ color: {CREAM}; }}
.save {{ background: #F1E6D4; }} .save span {{ color: {TERRA}; }}
.msg {{ left: 80px; top: 1528px; width: 920px; font-size: 34px; line-height: 1.42; color: {DARK}; }}
.msg b {{ font-weight: 600; color: {TERRA}; }}
.foot {{ left: 80px; top: 1712px; width: 920px; }}
.foot img {{ width: 52px; vertical-align: middle; }}
.foot span {{ font-family: Sora; font-weight: 700; font-size: 28px; color: {DARK}; vertical-align: middle; margin-left: 12px; }}
.foot .tag {{ float: right; font-family: Poppins; font-weight: 500; font-size: 26px; color: {BROWN}; margin-top: 8px; }}
</style></head><body>
<div class="abs top"><img class="abs ks" src="file://{A}/ks-rust-tone.png"></div>
<div class="abs bottom"></div>
<img class="abs ks2" src="file://{A}/ks-rust.png">

<div class="abs eyebrow"><div class="sq"><img src="{svg('phone', TERRA)}"></div><span>RECADO DA KIFER</span></div>
<h1 class="abs">Voltamos para<br>o número<br><em>de sempre</em></h1>
<div class="abs hand">pode salvar de novo</div>

<div class="abs shadow"></div>
<div class="abs card">
  <div class="avatar"><img src="file://{A}/ks-cream.png"></div>
  <div class="who"><div class="name">Luiza Kifer <img src="{svg('seal-check', TERRA)}"></div>
  <div class="role">Kifer Saúde · planos de saúde</div></div>
  <div class="line"></div>
  <div class="label">CELULAR E WHATSAPP</div>
  <div class="num">{ZAP}</div>
  <div class="btns">
    <div class="btn wa"><img src="{svg('whatsapp', '#FFFFFF')}"><span>Conversar</span></div><div class="btn call"><img src="{svg('phone', CREAM)}"><span>Ligar</span></div><div class="btn save"><img src="{svg('user-plus', TERRA)}"><span>Salvar</span></div>
  </div>
</div>

<div class="abs msg">Se você falava com a gente por outro número,<br><b>agora é só chamar por aqui.</b><br>Mesmo atendimento, mesma Luiza.</div>
<div class="abs foot"><img src="file://{A}/ks-rust.png"><span>Kifer Saúde</span><div class="tag">@kifer.saude</div></div>
</body></html>'''

open(f'{B}/stories.html', 'w').write(html)
HTML(string=html, base_url=B).write_pdf(f'{B}/stories.pdf')
doc = fitz.open(f'{B}/stories.pdf')
pix = doc[0].get_pixmap(matrix=fitz.Matrix(2160/810, 2160/810), alpha=False)
pix.save(f'{B}/stories@2x.png')
im = Image.open(f'{B}/stories@2x.png').convert('RGB').resize((1080, 1920), Image.LANCZOS)
im.save(OUT)
im.resize((540, 960), Image.LANCZOS).save(f'{B}/preview.png')
print(doc[0].rect, im.size)
