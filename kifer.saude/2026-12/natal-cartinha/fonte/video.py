import math, os, subprocess, io
from weasyprint import HTML
import fitz
from PIL import Image, ImageDraw

# Motion da cartinha de Natal (1080x1080, MP4 H.264 para WhatsApp)
# Reaproveita as funções e cores do gerador estático
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cartinha.py')
code = open(SRC).read().split("html = f'''")[0]
G = {}
exec(code, G)
B, A, HAND, AQUI = G['B'], G['A'], G['HAND'], G['AQUI']
TERRA, CREAM, SAND, MUST, BROWN, PAPER, SHADOW, TONE, INK = [G[k] for k in
    ('TERRA', 'CREAM', 'SAND', 'MUST', 'BROWN', 'PAPER', 'SHADOW', 'TONE', 'INK')]
hline, wrap, base, BODY = G['hline'], G['wrap'], G['base'], G['BODY']
OUT = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/quadrada-sem-som.mp4'
L = f'{B}/layers'; os.makedirs(L, exist_ok=True)

FONTS = f'''
@font-face {{ font-family: Sora; font-weight: 700; src: url(file://{A}/Sora-700.ttf); }}
@font-face {{ font-family: Hand; src: url(file://{HAND}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
.abs {{ position: absolute; }}
.hw {{ position: absolute; font-family: Hand; white-space: nowrap; }}
'''

def render(name, w, h, inner, css=''):
    html = f'''<!doctype html><html><head><style>{FONTS}
@page {{ size: {w}px {h}px; margin: 0; }}
body {{ width: {w}px; height: {h}px; position: relative; overflow: hidden; background: transparent; }}
{css}</style></head><body>{inner}</body></html>'''
    pdf = HTML(string=html, base_url=B).write_pdf()
    doc = fitz.open(stream=pdf, filetype='pdf')
    pix = doc[0].get_pixmap(matrix=fitz.Matrix(2/0.75, 2/0.75), alpha=True)
    im = Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGBA').resize((w, h), Image.LANCZOS)
    im.save(f'{L}/{name}.png')
    return im

# ------------------------------------------------------------- camadas
flake = render('flake', 800, 800, f'<img src="{G["icon"]("snowflake-fill", TONE)}" style="width:800px">')
spark = render('spark', 60, 60, f'<img src="{G["icon"]("star-four-fill", MUST)}" style="width:60px">')
brand = render('brand', 300, 70, f'<div style="font-family:Sora;font-weight:700;font-size:26px;color:{CREAM};padding-top:8px"><img src="file://{A}/ks-cream.png" style="width:44px;vertical-align:-10px;margin-right:10px">Kifer Saúde</div>')
UP = 700  # espaço acima do envelope no quadro local
env_back = render('env_back', 640, 420+UP, f'''<svg class="abs" style="left:0;top:0" width="640" height="{420+UP}" viewBox="0 {-UP} 640 {420+UP}">
<rect x="0" y="0" width="640" height="420" rx="16" fill="#C9AE8C"/></svg>''')
env_front = render('env_front', 640, 420+UP, f'''<svg class="abs" style="left:0;top:0" width="640" height="{420+UP}" viewBox="0 {-UP} 640 {420+UP}">
<path d="M16,0 L320,200 L624,0 Q640,0 640,16 L640,404 Q640,420 624,420 L16,420 Q0,420 0,404 L0,16 Q0,0 16,0 Z" fill="{SAND}"/>
<path d="M2,2 L320,200 L638,2" fill="none" stroke="#CDB394" stroke-width="4"/>
<path d="M0,420 L320,235 L640,420" fill="none" stroke="#CDB394" stroke-width="4"/></svg>''')
lines_html = ''.join(f'<div class="abs" style="left:0;top:{y}px;width:700px;height:2px;background:#F0E6D6"></div>' for y in range(112, 872, 56))
paper = render('paper', 700, 872, f'''<div class="abs" style="left:0;top:0;width:700px;height:872px;border-radius:22px;background:{PAPER};overflow:hidden">
{lines_html}<div class="abs" style="left:92px;top:0;width:3px;height:872px;background:#F0CDBF"></div></div>''')
galho = render('galho', 330, 446, f'<img src="{G["eucalipto"]()}" style="width:330px">')
selo = render('selo', 190, 190, f'<img src="{G["selo"]()}" style="width:190px">')

# linhas manuscritas, cada uma numa camada (para escrever uma de cada vez)
body = wrap(BODY, 34, 470)
KC = 4 + len(body)
specs = [('Para você,', 0, 34, TERRA, {}), ('Feliz Natal!', 2, 70, TERRA, dict(x=128, rot=-2.2, dy=-2))]
specs += [(ln, 4 + i, 34, INK, {}) for i, ln in enumerate(body)]
specs += [('com carinho,', KC, 32, BROWN, dict(x=150)), ('Luiza', KC + 2, 72, TERRA, dict(x=190, rot=-5, dy=-6))]
write = []  # (camada, nº de letras)
for i, (t, k, sz, col, kw) in enumerate(specs):
    im = render(f'line{i:02d}', 700, 872, hline(t, k, sz, col, **kw))
    write.append((im, len(t)))
    if i == 1:  # sublinhado amarelo logo depois do título
        und = render('underline', 700, 872, f'<svg class="abs" style="left:0;top:0" width="700" height="872"><path d="M132,{base(2)+18} C260,{base(2)+8} 420,{base(2)+24} 540,{base(2)+10}" fill="none" stroke="{MUST}" stroke-width="7" stroke-linecap="round" opacity=".85"/></svg>')
        write.append((und, 8))
heart = render('heart', 700, 872, f'<svg class="abs" style="left:0;top:0" width="700" height="872">{G["coracao"](KC)}</svg>')
write.append((heart, 5, (449, base(KC + 2) - 9)))

# aba do envelope, desenhada a cada quadro (fechada aponta para baixo, aberta para cima)
def flap(ay):
    SS = 2; H = 240
    im = Image.new('RGBA', (640*SS, 2*H*SS), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    outer = ay >= 0
    k = abs(ay) / 230
    base_c = (0xDC, 0xC6, 0xA8) if outer else (0xD3, 0xBB, 0x9C)
    c = tuple(int(v + (255 - v) * 0.10 * (1 - k)) for v in base_c)
    pts = [(0, H*SS), (640*SS, H*SS), (320*SS, (H + ay)*SS)]
    dr.polygon(pts, fill=c + (255,))
    dr.line(pts + [pts[0]], fill=(0xC5, 0xAA, 0x88, 255), width=4*SS, joint='curve')
    return im.resize((640, 2*H), Image.LANCZOS), H

# ------------------------------------------------------------- animação
FPS, DUR, S = 30, 12.5, 1080
FMT = os.environ.get('FORMATO', 'quadrado')   # 'stories' gera 1080x1920
W, H = S, (1920 if FMT == 'stories' else S)
OY = (H - S) // 2
if FMT == 'stories':
    OUT = os.environ.get('KIFER_SAIDA', AQUI + '/..') + '/stories-sem-som.mp4'
    boas = render('boas', 700, 160, f'<div style="font-family:Hand;font-size:62px;color:{MUST};text-align:center;line-height:160px">Boas festas!</div>')
def clamp(x): return max(0.0, min(1.0, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def out_cubic(x): return 1 - (1 - x) ** 3
def in_out(x): return 4*x**3 if x < .5 else 1 - (-2*x + 2)**3 / 2
def out_back(x, k=1.6): return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x

def place(canvas, img, cx, cy, rot=0.0, scale=1.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01: return
    cy = cy + OY
    w, h = img.size
    th = math.radians(rot)
    a, b = math.cos(th) / scale, math.sin(th) / scale
    d, e = -math.sin(th) / scale, math.cos(th) / scale
    c = w/2 - (a*cx + b*cy); f = h/2 - (d*cx + e*cy)
    lay = img.convert('RGBa').transform((W, H), Image.AFFINE, (a, b, c, d, e, f), resample=Image.BICUBIC).convert('RGBA')
    if alpha < 1:
        lay.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
    canvas.alpha_composite(lay)

import numpy as np
from skimage.morphology import skeletonize
from scipy import ndimage as ndi

def stroke_time(img, hint=None):
    """Ordem do traço: segue o esqueleto de cada letra, da esquerda para a direita,
    e deixa acentos e pingos para depois da palavra, como quem escreve de verdade."""
    al = np.asarray(img.getchannel('A')).astype(np.float32) / 255
    sk = skeletonize(al > 0.35)
    lab, n = ndi.label(sk, structure=np.ones((3, 3)))
    objs = ndi.find_objects(lab)
    comps = []
    for i, sl in enumerate(objs, 1):
        m = lab[sl] == i
        ys, xs = np.nonzero(m)
        ys = ys + sl[0].start; xs = xs + sl[1].start
        comps.append(dict(id=i, n=len(xs), x0=xs.min(), x1=xs.max(), xc=xs.mean(), pts=set(zip(ys.tolist(), xs.tolist()))))
    big = sorted([c for c in comps if c['n'] >= 30], key=lambda c: c['x0'])
    small = [c for c in comps if c['n'] < 30]
    order = []
    for c in big:
        order.append(c)
        for sm in [s_ for s_ in small if c['x0'] - 4 <= s_['xc'] <= c['x1'] + 4 and not s_.get('used')]:
            sm['used'] = True; order.append(sm)
    for sm in small:
        if not sm.get('used'): order.append(sm)
    T = np.full(al.shape, np.nan, np.float32)
    t = 0.0
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for c in order:
        pts = c['pts']
        ends = [p for p in pts if sum((p[0]+dy, p[1]+dx) in pts for dy, dx in nb) == 1]
        if hint is not None and ends:
            start = min(ends, key=lambda p: (p[0]-hint[1])**2 + (p[1]-hint[0])**2)
        else:
            start = min(ends or pts, key=lambda p: (p[1], p[0]))
        seen = set(); stack = [start]
        while stack:
            p = stack.pop()
            if p in seen: continue
            seen.add(p); T[p] = t; t += 1
            nxt = [(p[0]+dy, p[1]+dx) for dy, dx in nb if (p[0]+dy, p[1]+dx) in pts and (p[0]+dy, p[1]+dx) not in seen]
            nxt.sort(key=lambda q: -q[1])  # prefere seguir para a direita
            stack.extend(nxt)
        t += 14  # pena levantada entre um traço e outro
    skm = ~np.isnan(T)
    _, (iy, ix) = ndi.distance_transform_edt(~skm, return_indices=True)
    full = T[iy, ix] / max(t, 1)
    return al, full, t

def draw_on(layer, p, soft=0.018):
    al, T, _ = layer
    if p <= 0: return None
    k = np.clip((p * (1 + soft) - T) / soft, 0, 1) if p < 1 else 1.0
    a = (al * k * 255).astype(np.uint8)
    return a

# tempo da escrita, proporcional ao comprimento real do traço de cada linha
W0, W1, GAP = 3.55, 9.2, 0.12
layers = []
from scipy.spatial import cKDTree
for w_ in write:
    im = w_[0]; hint = w_[2] if len(w_) > 2 else None
    if im is heart:
        # o coração segue a própria linha do desenho, do começo ao fim
        al = np.asarray(im.getchannel('A')).astype(np.float32) / 255
        lin = np.array(G['CORACAO_LINHA'])
        yy, xx = np.mgrid[0:al.shape[0], 0:al.shape[1]]
        _, idx = cKDTree(lin).query(np.c_[xx.ravel(), yy.ravel()])
        T = (idx / (len(lin) - 1)).reshape(al.shape).astype(np.float32); ln = 120
    else:
        al, T, ln = stroke_time(im, hint)
    col = Image.new('RGBA', im.size, (0, 0, 0, 0)); col.paste(im.convert('RGB'), (0, 0))
    layers.append((col, (al, T, ln)))
tot = sum(l[1][2] for l in layers)
span = W1 - W0 - GAP * len(layers)
sched, t0 = [], W0
for col, data in layers:
    dur = span * data[2] / tot
    sched.append((col, data, t0, t0 + dur)); t0 += dur + GAP
# o coração merece seu tempo: desenhado em 0,7 s
col, data, a0, b0 = sched[-1]
sched[-1] = (col, data, a0 + 0.1, a0 + 0.8)

shadow_base = Image.new('RGBA', paper.size, SHADOW)
shadow_base.putalpha(paper.getchannel('A').point(lambda v: int(v * .85)))
FLAKES = [(760, -300+380, 520+380, 14, 2.2), (470, 790+235, -170+235, -8, -3.0), (230, 900+115, 610+115, 20, 4.0)]
SPARKS = [(434, 50, 34, 0.0), (51, 391, 22, 1.3), (973, 483, 26, 2.1), (1010, 990, 20, 0.7), (120, 1000, 18, 2.6)]
if FMT == 'stories':
    FLAKES += [(620, 160, -300, 10, 1.6), (380, 960, -180, -12, -2.4), (560, 930, 1300, 18, 2.0), (300, 120, 1230, -6, -3.2)]
    SPARKS += [(300, -150, 26, 0.4), (820, -260, 20, 1.8), (980, -60, 18, 2.9), (60, 1180, 24, 1.1), (700, 1320, 20, 2.2), (980, 1150, 26, 0.2)]
flk = {w: flake.resize((w, w), Image.LANCZOS) for w, *_ in FLAKES}

def frame(t):
    cv = Image.new('RGBA', (W, H), TERRA)
    for w, cx, cy, r0, sp in FLAKES:
        place(cv, flk[w], cx, cy, r0 + sp * t, 1.0, 0.6 + 0.4 * out_cubic(prog(t, 0, 1.2)))
    for x, y, sz, ph in SPARKS:
        tw = 0.75 + 0.25 * math.sin(t * 2.4 + ph * 2)
        place(cv, spark, x, y, 0, sz / 60 * tw * out_back(prog(t, 0.2 + ph * 0.15, 0.7 + ph * 0.15)), 1)
    pb = out_cubic(prog(t, 0.25, 0.95))
    if FMT == 'stories':
        bb = brand.getchannel('A').getbbox(); bw = bb[2] - bb[0]
        place(cv, brand, 540 - bb[0] - bw / 2 + 150, -150 + lerp(18, 0, pb), 0, 1.3, pb)
        pf = out_cubic(prog(t, 10.4, 11.2))
        place(cv, boas, 540, 1175 + lerp(20, 0, pf), -3, 1, pf)
    else:
        place(cv, brand, 64 + 150, 26 + 35 + lerp(18, 0, pb), 0, 1, pb)
    # envelope aberto entra pela direita, de baixo
    # entra fechado pelo centro, abre, e depois desliza para o canto
    pe = out_cubic(prog(t, 0.15, 1.05))
    pm = in_out(prog(t, 2.6, 3.4))
    ex = lerp(540, 790, pm)
    ey = lerp(lerp(1300, 650, pe), 770, pm)
    er = lerp(lerp(10, -3, pe), 9, pm)
    letter = paper.copy()
    for col, data, a, b in sched:
        am = draw_on(data, prog(t, a, b))
        if am is not None:
            lay = col.copy(); lay.putalpha(Image.fromarray(am)); letter.alpha_composite(lay)
    SA = 0.5
    po = in_out(prog(t, 1.15, 1.8))
    ay = lerp(230, -230, po)
    fl, FH = flap(ay)
    pa = in_out(prog(t, 1.85, 2.6))
    loc = Image.new('RGBA', env_back.size, (0, 0, 0, 0))
    loc.alpha_composite(env_back)
    if ay < 0: loc.alpha_composite(fl, (0, UP - FH))
    if t < 2.6:
        # a carta sobe de dentro do envelope
        sm = letter.resize((int(700*SA), int(872*SA)), Image.LANCZOS)
        ly = lerp(330, -200, pa) + UP
        top = int(ly - sm.size[1]/2)
        clip = Image.new('RGBA', loc.size, (0, 0, 0, 0))
        clip.alpha_composite(sm, (int(320 - sm.size[0]/2), top))
        m = Image.new('L', loc.size, 0); ImageDraw.Draw(m).rectangle([0, 0, 640, UP + 410], fill=255)
        clip.putalpha(Image.composite(clip.getchannel('A'), Image.new('L', loc.size, 0), m))
        loc.alpha_composite(clip)
    loc.alpha_composite(env_front)
    if ay >= 0: loc.alpha_composite(fl, (0, UP - FH))
    rr = math.radians(er); dyc = (420 + UP) / 2 - (UP + 210)
    place(cv, loc, ex - dyc * math.sin(rr), ey + dyc * math.cos(rr), er, 1, clamp(pe * 2))
    if t >= 2.6:
        # depois de sair, ela voa para a frente e assenta na mesa
        pl = in_out(prog(t, 2.6, 3.4))
        v = -200 - 210
        sx, sy = 540 - v * math.sin(math.radians(-3)), 650 + v * math.cos(math.radians(-3))
        cx, cy = lerp(sx, 466, pl), lerp(sy, 524, pl)
        rot, sc = lerp(-3, -4, pl), lerp(SA, 1.0, pl)
        place(cv, shadow_base, cx + lerp(2, 16, pl), cy + lerp(3, 20, pl), rot, sc, 0.95 * clamp(pl * 2))
        place(cv, letter, cx, cy, rot, sc, 1)
    # ramo de eucalipto entra crescendo e balança de leve
    pg = prog(t, 3.0, 3.9)
    if pg > 0:
        sway = 1.2 * math.sin((t - 3.9) * 1.7) * clamp((t - 3.6) / 1.0)
        place(cv, galho, lerp(930, 887, out_cubic(pg)), lerp(200, 257, out_cubic(pg)), lerp(-14, 4, out_back(pg, 1.3)) + sway, lerp(0.7, 1.0, out_back(pg, 1.3)), clamp(pg * 2.5))
    # selo de cera carimbado no fim
    ps = prog(t, 9.8, 10.4)
    if ps > 0:
        place(cv, selo, 735, 885, lerp(-40, -12, out_cubic(ps)), lerp(2.2, 1.0, out_back(ps, 2.2)), clamp(ps * 3))
        # anel de brilho do carimbo
        pr = prog(t, 10.1, 10.8)
        if 0 < pr < 1:
            ring = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            dr = ImageDraw.Draw(ring); r = lerp(95, 175, out_cubic(pr))
            dr.ellipse([735 - r, 885 + OY - r, 735 + r, 885 + OY + r], outline=(228, 186, 114, int(200 * (1 - pr))), width=5)
            cv.alpha_composite(ring)
    return cv.convert('RGB')

if __name__ == '__main__':
    import sys
    print('coração', sched[-1][2:], 'fim escrita', sched[-2][3])
    if len(sys.argv) > 1:  # prévias de quadros: python3 video.py 1.0 3.0 ...
        for ts in sys.argv[1:]:
            frame(float(ts)).save(f'{B}/frame-{ts}.png')
        raise SystemExit
    n = int(FPS * DUR)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
        '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
        '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', OUT],
        stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    frame(DUR - 0.01).save(f'{B}/frame-last.png')
    print('ok', OUT)
