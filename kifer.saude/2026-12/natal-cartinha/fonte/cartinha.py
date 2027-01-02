import base64, math, os
from weasyprint import HTML
import fitz
from PIL import Image

# Cartinha de Natal 1080x1080 para WhatsApp (25/12), clientes da Kifer Saúde
import os
from marca_kifer import A, B, HAND, AQUI, icones
icones('fill', ['snowflake', 'star-four', 'heart'], '-fill')
OUT = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/quadrada.png'
os.makedirs(B, exist_ok=True)

TERRA = '#842A12'; DARK = '#2A180C'; CREAM = '#F6F0E4'; SAND = '#E4D2BA'
MUST = '#E4BA72'; BROWN = '#7B6B5E'; PAPER = '#FCF9F3'; SHADOW = '#5A1C0B'; DEEP = '#6E220E'
TONE = '#8F3016'  # um pouco mais claro que o terra, para o tom sobre tom


import random
from PIL import ImageFont
INK = '#3B2216'
LINE0, STEP = 112, 56
def base(k): return LINE0 + STEP*k

def wrap(text, size, width):
    f = ImageFont.truetype(HAND, size)
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    out.append(cur)
    return out

def hline(text, k, size, color, x=118, rot=None, dy=None, cls=''):
    r = random.Random(k*31 + len(text))
    rot = r.uniform(-0.9, 0.6) if rot is None else rot
    dy = r.uniform(-3, 1) if dy is None else dy
    x = x + r.uniform(-4, 6)
    top = base(k) - 1.30*size - 4 + dy
    return (f'<div class="hw {cls}" style="left:{x:.1f}px;top:{top:.1f}px;font-size:{size}px;'
            f'line-height:{2.15*size:.1f}px;color:{color};transform:rotate({rot:.2f}deg)">{text}</div>')

BODY = 'Obrigada por confiar em mim para cuidar da saúde de quem você ama. Que o seu Natal seja leve, cheio de paz e de abraços apertados.'
def carta():
    h = [hline('Para você,', 0, 34, TERRA)]
    h.append(hline('Feliz Natal!', 2, 70, TERRA, x=128, rot=-2.2, dy=-2))
    body = wrap(BODY, 34, 470)
    for i, ln in enumerate(body):
        h.append(hline(ln, 4 + i, 34, INK))
    kc = 4 + len(body)
    h.append(hline('com carinho,', kc, 32, BROWN, x=150))
    h.append(hline('Luiza', kc + 2, 72, TERRA, x=190, rot=-5, dy=-6))
    return ''.join(h), kc
CARTA, KC = carta()

def coracao(KC, color=None):
    """Coraçãozinho feito num traço só, como caneta: começa na ponta de baixo,
    sobe pela esquerda, faz as duas curvas e desce passando um pouco do início."""
    color = color or TERRA
    import random as _r
    rnd = _r.Random(7)
    segs = [((0, 36), (-10, 26), (-30, 14), (-30, -2)),
            ((-30, -2), (-30, -18), (-8, -22), (-1, -6)),
            ((-1, -6), (6, -23), (31, -21), (30, -3)),
            ((30, -3), (29, 14), (12, 26), (1, 38)),
            ((1, 38), (0, 41), (-2, 43), (-6, 46))]
    pts = []
    for si, (a, b, c, d) in enumerate(segs):
        for i in range(24):
            t = i / 24
            x = (1-t)**3*a[0] + 3*(1-t)**2*t*b[0] + 3*(1-t)*t*t*c[0] + t**3*d[0]
            y = (1-t)**3*a[1] + 3*(1-t)**2*t*b[1] + 3*(1-t)*t*t*c[1] + t**3*d[1]
            pts.append((x + rnd.uniform(-.35, .35), y + rnd.uniform(-.35, .35)))
    pts.append(segs[-1][3])
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(i-1, 0)]; x1, y1 = pts[min(i+1, n-1)]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        u = i / (n - 1)
        w = 2.5 + 0.8 * math.sin(u * 9.5) + rnd.uniform(-.25, .25)
        w *= min(1, u / 0.06) * min(1, (1 - u) / 0.12) ** 0.7  # afina no começo e no fim
        w = max(w, 0.5)
        left.append((x + nx*w, y + ny*w)); right.append((x - nx*w, y - ny*w))
    poly = ' '.join(f'{x:.2f},{y:.2f}' for x, y in left + right[::-1])
    hx, hy = 446, base(KC + 2) - 40
    global CORACAO_LINHA
    th = math.radians(-6); sc = 0.86
    CORACAO_LINHA = [(hx + sc*(x*math.cos(th) - y*math.sin(th)), hy + sc*(x*math.sin(th) + y*math.cos(th))) for x, y in pts]
    return (f'<g transform="translate({hx} {hy}) rotate(-6) scale(0.86)">'
            f'<polygon points="{poly}" fill="{color}" stroke="{color}" stroke-width=".6" stroke-linejoin="round"/></g>')


def b64(s):
    return 'data:image/svg+xml;base64,' + base64.b64encode(s.encode()).decode()

def icon(name, color):
    s = open(f'{B}/{name}.svg').read().replace('fill="currentColor"', f'fill="{color}"')
    return b64(s)

def eucalipto():
    # ramo de eucalipto em vetor: folhas em duas cores, galho com um raminho lateral
    VW, VH = 340, 460
    def leaf(x, y, ang, ln, wd, c1, c2):
        p = f'M0,0 C{ln*.22:.1f},{-wd:.1f} {ln*.86:.1f},{-wd*.92:.1f} {ln:.1f},0 C{ln*.86:.1f},{wd*.92:.1f} {ln*.22:.1f},{wd:.1f} 0,0 Z'
        top = f'M0,0 C{ln*.22:.1f},{-wd:.1f} {ln*.86:.1f},{-wd*.92:.1f} {ln:.1f},0 Z'
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">'
                f'<path d="{p}" fill="{c1}"/><path d="{top}" fill="{c2}"/>'
                f'<path d="M{ln*.04:.1f},0 Q{ln*.5:.1f},{-wd*.06:.1f} {ln*.9:.1f},0" stroke="#5B7356" stroke-width="2" fill="none" opacity=".45"/></g>')
    def bez(p0, p1, p2, t):
        x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
        y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
        dx = 2*(1-t)*(p1[0]-p0[0]) + 2*t*(p2[0]-p1[0]); dy = 2*(1-t)*(p1[1]-p0[1]) + 2*t*(p2[1]-p1[1])
        return x, y, math.degrees(math.atan2(dy, dx))
    PAL = [('#A7B8A0', '#8DA287'), ('#94A98E', '#7A9175'), ('#B3C2AC', '#98AC92'), ('#859B80', '#6C8467')]
    main = ((70, 440), (110, 230), (250, 28))
    side = ((112, 262), (190, 230), (300, 196))
    out = [f'<path d="M{main[0][0]},{main[0][1]} Q{main[1][0]},{main[1][1]} {main[2][0]},{main[2][1]}" stroke="#7A6450" stroke-width="5" fill="none" stroke-linecap="round"/>',
           f'<path d="M{side[0][0]},{side[0][1]} Q{side[1][0]},{side[1][1]} {side[2][0]},{side[2][1]}" stroke="#7A6450" stroke-width="3.5" fill="none" stroke-linecap="round"/>']
    leaves = []
    for i, t in enumerate([.12, .22, .32, .42, .52, .61, .70, .78, .86, .93, 1.0]):
        x, y, a = bez(*main, t)
        sd = 1 if i % 2 == 0 else -1
        ln = 88 - i * 4.4
        leaves.append((y, leaf(x, y, a + sd * (58 - i * 2), ln, ln * .5, *PAL[i % 4])))
    for i, t in enumerate([.3, .5, .68, .84, 1.0]):
        x, y, a = bez(*side, t)
        sd = -1 if i % 2 == 0 else 1
        ln = 64 - i * 4
        leaves.append((y, leaf(x, y, a + sd * 55, ln, ln * .5, *PAL[(i + 1) % 4])))
    for z, l in sorted(leaves, key=lambda v: -v[0]):
        out.append(l)
    for (bx, by, br) in [(96, 330, 11), (114, 342, 9), (84, 350, 8), (232, 228, 9), (248, 216, 7.5), (222, 210, 7)]:
        out.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="#B23B1C"/><circle cx="{bx-br*.35:.1f}" cy="{by-br*.35:.1f}" r="{br*.3:.1f}" fill="#E2785A"/>')
    return b64(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}">{"".join(out)}</svg>')

def selo():
    # selo de cera com borda irregular
    pts = []
    for i in range(48):
        a = 2*math.pi*i/48
        r = 92 + (6 if i % 2 else 0) + 3*math.sin(i*1.7)
        pts.append(f'{100+r*math.cos(a):.1f},{100+r*math.sin(a):.1f}')
    heart = open(f'{B}/heart-fill.svg').read().split('<path d="')[1].split('"')[0]
    return b64(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">
<polygon points="{' '.join(pts)}" fill="#9C3318"/>
<circle cx="100" cy="100" r="70" fill="#8A2C13"/>
<circle cx="100" cy="100" r="70" fill="none" stroke="#B4492A" stroke-width="4"/>
<g transform="translate(62 64) scale(0.3)"><path d="{heart}" fill="{MUST}"/></g></svg>''')

def dots(color, size=44, r=2.4):
    return b64(f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}"><circle cx="{size/2}" cy="{size/2}" r="{r}" fill="{color}"/></svg>')

html = f'''<!doctype html><html><head><style>
@font-face {{ font-family: Sora; font-weight: 700; src: url(file://{A}/Sora-700.ttf); }}
@font-face {{ font-family: Sora; font-weight: 800; src: url(file://{A}/Sora-800.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 400; src: url(file://{A}/Poppins-400.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 500; src: url(file://{A}/Poppins-500.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 600; src: url(file://{A}/Poppins-600.ttf); }}
@font-face {{ font-family: Hand; src: url(file://{HAND}); }}
@page {{ size: 1080px 1080px; margin: 0; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1080px; position: relative; overflow: hidden; background: {TERRA}; font-family: Poppins; }}
.abs {{ position: absolute; }}
.flake1 {{ width: 760px; left: -300px; top: 520px; transform: rotate(14deg); }}
.flake2 {{ width: 470px; left: 790px; top: -170px; transform: rotate(-8deg); }}
.flake3 {{ width: 230px; left: 900px; top: 610px; transform: rotate(20deg); }}
.spark {{ width: 34px; }}

.env {{ left: 470px; top: 560px; width: 640px; height: 420px; transform: rotate(9deg); }}
.env .bodyE {{ position: absolute; left: 0; top: 0; width: 640px; height: 420px; border-radius: 18px; background: {SAND}; }}
.env svg {{ position: absolute; left: 0; top: 0; }}

.lshadow {{ left: 132px; top: 108px; width: 700px; height: 872px; border-radius: 22px; background: {SHADOW}; transform: rotate(-4deg); opacity: .85; }}
.letter {{ left: 116px; top: 88px; width: 700px; height: 872px; border-radius: 22px; transform: rotate(-4deg);
  background-color: {PAPER};
  overflow: hidden; }}
.ln {{ position: absolute; left: 0; width: 700px; height: 2px; background: #F0E6D6; }}
.margin {{ position: absolute; left: 92px; top: 0; width: 3px; height: 872px; background: #F0CDBF; }}
.hw {{ position: absolute; font-family: Hand; white-space: nowrap; }}
.brand {{ left: 64px; top: 26px; font-family: Sora; font-weight: 700; font-size: 26px; color: {CREAM}; }}
.brand img {{ width: 44px; vertical-align: -10px; margin-right: 10px; }}
.para {{ position: absolute; left: 118px; top: 58px; font-family: Hand; font-size: 38px; color: {TERRA}; }}
.h {{ position: absolute; left: 112px; top: 140px; font-family: Sora; font-weight: 800; font-size: 136px; line-height: .98; letter-spacing: -6px; color: {DARK}; }}
.h .nat {{ position: relative; color: {TERRA}; }}
.hl {{ position: absolute; left: 100px; top: 300px; width: 420px; height: 64px; background: {MUST}; opacity: .55; transform: rotate(-2deg); border-radius: 8px; }}
.txt {{ position: absolute; left: 118px; top: 440px; width: 520px; font-size: 31px; line-height: 1.5; color: {DARK}; }}
.txt b {{ font-weight: 600; color: {TERRA}; }}
.ass1 {{ position: absolute; left: 120px; top: 666px; font-family: Hand; font-size: 30px; color: {BROWN}; }}
.ass2 {{ position: absolute; left: 150px; top: 690px; font-family: Hand; font-size: 66px; color: {TERRA}; transform: rotate(-4deg); }}
.sig {{ position: absolute; left: 120px; top: 818px; font-family: Poppins; font-weight: 500; font-size: 21px; letter-spacing: 1px; color: {BROWN}; }}
.sig img {{ width: 30px; vertical-align: -6px; margin-right: 8px; }}

.galho {{ left: 722px; top: 34px; width: 330px; transform: rotate(4deg); }}
.selo {{ left: 640px; top: 790px; width: 190px; transform: rotate(-12deg); }}
</style></head><body>
<img class="abs flake1" src="{icon('snowflake-fill', TONE)}">
<img class="abs flake2" src="{icon('snowflake-fill', TONE)}">
<img class="abs flake3" src="{icon('snowflake-fill', TONE)}">
<div class="abs brand"><img src="file://{A}/ks-cream.png">Kifer Saúde</div>
<img class="abs spark" style="left:420px;top:34px" src="{icon('star-four-fill', MUST)}">
<img class="abs spark" style="left:40px;top:380px;width:22px" src="{icon('star-four-fill', MUST)}">
<img class="abs spark" style="left:960px;top:470px;width:26px" src="{icon('star-four-fill', MUST)}">
<img class="abs spark" style="left:1000px;top:980px;width:20px" src="{icon('star-four-fill', MUST)}">

<div class="abs env"><div class="bodyE"></div>
<svg width="640" height="420" viewBox="0 0 640 420">
<path d="M0,420 L320,215 L640,420 Z" fill="#D8C2A5"/>
<path d="M0,0 L320,230 L640,0" fill="none" stroke="#CDB394" stroke-width="5"/>
<path d="M0,420 L320,215 L640,420" fill="none" stroke="#CDB394" stroke-width="4"/>
</svg></div>

<div class="abs lshadow"></div>
<div class="abs letter">
  {''.join(f'<div class="ln" style="top:{y}px"></div>' for y in range(112, 872, 56))}
  <div class="margin"></div>
  <svg class="abs" style="left:0;top:0" width="700" height="872" viewBox="0 0 700 872">
    <path d="M132,{base(2)+18} C260,{base(2)+8} 420,{base(2)+24} 540,{base(2)+10}" fill="none" stroke="{MUST}" stroke-width="7" stroke-linecap="round" opacity=".85"/>
    {coracao(KC)}
  </svg>
  {CARTA}
</div>

<img class="abs galho" src="{eucalipto()}">
<img class="abs selo" src="{selo()}">
</body></html>'''

open(f'{B}/cartinha.html', 'w').write(html)
HTML(string=html, base_url=B).write_pdf(f'{B}/cartinha.pdf')
doc = fitz.open(f'{B}/cartinha.pdf')
pix = doc[0].get_pixmap(matrix=fitz.Matrix(2160/810, 2160/810), alpha=False)
pix.save(f'{B}/cartinha@2x.png')
im = Image.open(f'{B}/cartinha@2x.png').convert('RGB').resize((1080, 1080), Image.LANCZOS)
im.save(OUT)
print(doc[0].rect, im.size)
