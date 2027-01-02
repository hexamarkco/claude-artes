"""Cartinha de Ano Novo 2027 em stories (1080x1920, 30 fps, 17 s).
Conceito: o lacre do envelope é um relógio. Quando dá meia-noite ele salta, os fogos
abrem no céu do Rio, a aba levanta e a carta sai com a lista de desejos para 2027.
Uso: python3 .gerador-motion.py            -> vídeo sem som
     python3 .gerador-motion.py 1.0 3.0    -> prévias de quadros em B"""
import base64, io, math, os, random, subprocess, sys
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

from marca_kifer import A, B, HAND, AQUI
OUT = __import__('os').environ.get('KIFER_SAIDA', AQUI + '/..') + '/stories-sem-som.mp4'
os.makedirs(B, exist_ok=True)

NIGHT, TONE, TONE2, HILL1, HILL2 = '#2A180C', '#3A2415', '#33200F', '#442A18', '#371F10'
TERRA, TERRA_L, TERRA_D = '#842A12', '#9A3A1E', '#6E220E'
CREAM, SAND, SAND_D, MUST = '#F6F0E4', '#E4D2BA', '#D3BB9C', '#E4BA72'
BROWN, PAPER, SHADOW, INK, SAGE, CORAL = '#7B6B5E', '#FCF9F3', '#170C05', '#3B2216', '#94A98E', '#D9704C'
W, H, FPS, DUR = 1080, 1920, 30, 17.0
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

# ------------------------------------------------------------- utilidades
def clamp(x): return max(0.0, min(1.0, x))
def prog(t, a, b): return clamp((t - a) / (b - a))
def out_cubic(x): return 1 - (1 - x) ** 3
def in_out(x): return 4*x**3 if x < .5 else 1 - (-2*x + 2)**3 / 2
def out_back(x, k=1.6): return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def mix(c1, c2, x): return tuple(int(lerp(a, b, x)) for a, b in zip(c1, c2))

def place(cv, img, cx, cy, rot=0.0, scale=1.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01: return
    w, h = img.size; th = math.radians(rot)
    ex = (abs(w*math.cos(th)) + abs(h*math.sin(th))) * scale / 2 + 3
    ey = (abs(w*math.sin(th)) + abs(h*math.cos(th))) * scale / 2 + 3
    x0, y0 = max(0, int(cx-ex)), max(0, int(cy-ey)); x1, y1 = min(W, int(cx+ex)+1), min(H, int(cy+ey)+1)
    if x1 <= x0 or y1 <= y0: return
    a, b = math.cos(th)/scale, math.sin(th)/scale
    d, e = -math.sin(th)/scale, math.cos(th)/scale
    lx, ly = cx - x0, cy - y0
    lay = img.convert('RGBa').transform((x1-x0, y1-y0), Image.AFFINE,
        (a, b, w/2-(a*lx+b*ly), d, e, h/2-(d*lx+e*ly)), resample=Image.BICUBIC).convert('RGBA')
    if alpha < 1: lay.putalpha(lay.getchannel('A').point(lambda v: int(v*alpha)))
    cv.alpha_composite(lay, (x0, y0))

def render(w, h, inner):
    from weasyprint import HTML
    import pymupdf
    html = f'''<!doctype html><html><head><style>
@font-face {{ font-family: Sora; font-weight: 700; src: url(file://{A}/Sora-700.ttf); }}
@font-face {{ font-family: Hand; src: url(file://{HAND}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }} .abs {{ position: absolute; }}
.hw {{ position: absolute; font-family: Hand; white-space: nowrap; }}
@page {{ size: {w}px {h}px; margin: 0; }} body {{ width: {w}px; height: {h}px; position: relative; overflow: hidden; }}
</style></head><body>{inner}</body></html>'''
    doc = pymupdf.open(stream=HTML(string=html, base_url=B).write_pdf(), filetype='pdf')
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(2/0.75, 2/0.75), alpha=True)
    return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGBA').resize((w, h), Image.LANCZOS)

def svg(w, h, body, vb=None):
    return f'<svg class="abs" style="left:0;top:0" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">{body}</svg>'

# ------------------------------------------------------------- cenário
def cenario():
    """Noite tom sobre tom: fogos grandes apagados no céu e o Pão de Açúcar no horizonte."""
    def fogo(cx, cy, R, n, rot, c, sw):
        s = ''
        for i in range(n):
            a = math.radians(rot + 360*i/n); k = 1 if i % 2 == 0 else .72
            s += (f'<line x1="{cx+R*.24*math.cos(a):.1f}" y1="{cy+R*.24*math.sin(a):.1f}" x2="{cx+R*.8*k*math.cos(a):.1f}" y2="{cy+R*.8*k*math.sin(a):.1f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
                  f'<circle cx="{cx+R*.95*k*math.cos(a):.1f}" cy="{cy+R*.95*k*math.sin(a):.1f}" r="{sw*.72:.1f}" fill="{c}"/>')
        return s
    s = f'<rect width="{W}" height="{H}" fill="{NIGHT}"/>'
    s += fogo(120, 150, 330, 18, 4, TONE, 15) + fogo(1010, 560, 380, 20, 9, TONE2, 17)
    s += fogo(20, 960, 330, 16, 2, TONE2, 16) + fogo(960, 1330, 250, 16, 6, TONE, 12)
    # morros: ao fundo a serra, na frente Urca e Pão de Açúcar com o fio do bondinho
    s += f'<path d="M0,1700 C90,1660 150,1640 230,1660 C300,1600 345,1560 382,1560 C420,1560 450,1625 520,1655 C600,1640 660,1668 760,1672 C880,1650 960,1662 1080,1640 L1080,1920 L0,1920 Z" fill="{HILL2}"/>'
    s += f'<path d="M430,1786 C480,1742 530,1716 590,1712 C640,1710 668,1734 700,1760 C722,1700 742,1604 800,1584 C858,1566 900,1614 926,1690 C940,1732 962,1764 1000,1786 L1080,1790 L1080,1920 L430,1920 Z" fill="{HILL1}"/>'
    s += f'<path d="M592,1712 Q700,1668 796,1586" fill="none" stroke="{HILL1}" stroke-width="3"/><rect x="684" y="1664" width="24" height="16" rx="5" fill="{HILL1}"/>'
    s += f'<rect x="0" y="1784" width="{W}" height="140" fill="#23130A"/>'
    for y, segs in [(1806, [(60, 150), (330, 90), (640, 190), (930, 80)]), (1834, [(180, 200), (520, 70), (800, 160)]), (1864, [(40, 90), (380, 180), (700, 90), (960, 100)])]:
        for x, l in segs: s += f'<path d="M{x},{y} q{l/4},-7 {l/2},0 t{l/2},0" fill="none" stroke="{HILL1}" stroke-width="5" stroke-linecap="round"/>'
    return render(W, H, svg(W, H, s))

UP = 700
def envelope():
    back = render(640, 420+UP, svg(640, 420+UP, f'<rect width="640" height="420" rx="16" fill="{SAND_D}"/>', f'0 {-UP} 640 {420+UP}'))
    front = render(640, 420+UP, svg(640, 420+UP, f'''
<path d="M16,0 L320,200 L624,0 Q640,0 640,16 L640,404 Q640,420 624,420 L16,420 Q0,420 0,404 L0,16 Q0,0 16,0 Z" fill="{TERRA}"/>
<path d="M2,2 L320,200 L638,2" fill="none" stroke="{TERRA_D}" stroke-width="4"/>
<path d="M4,416 L320,235 L636,416" fill="none" stroke="{TERRA_D}" stroke-width="4"/>''', f'0 {-UP} 640 {420+UP}'))
    return back, front

def aba(ay):
    SS = 2; HH = 240
    im = Image.new('RGBA', (640*SS, 2*HH*SS), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    fora = ay >= 0; k = 1 - abs(ay)/230
    c = mix(rgb(TERRA_L if fora else SAND), (255, 255, 255), .10*k)
    pts = [(4*SS, HH*SS), (636*SS, HH*SS), (320*SS, (HH+ay)*SS)]
    dr.polygon(pts, fill=c+(255,))
    dr.line(pts+[pts[0]], fill=rgb(TERRA_D if fora else '#C5AA88')+(255,), width=4*SS, joint='curve')
    return im.resize((640, 2*HH), Image.LANCZOS), HH

# ------------------------------------------------------------- relógio que é o lacre
def relogio_base():
    pts = []
    for i in range(96):
        a = 2*math.pi*i/96; r = 93 + 3.6*math.sin(i*2*math.pi/8) + 1.6*math.sin(i*.9)
        pts.append(f'{100+r*math.cos(a):.1f},{100+r*math.sin(a):.1f}')
    s = f'<polygon points="{" ".join(pts)}" fill="{MUST}"/><circle cx="100" cy="100" r="76" fill="#CB9C52"/><circle cx="100" cy="100" r="71" fill="{PAPER}"/>'
    for i in range(1, 12):
        a = math.radians(i*30-90); r0 = 55 if i % 3 == 0 else 59
        s += f'<line x1="{100+r0*math.cos(a):.1f}" y1="{100+r0*math.sin(a):.1f}" x2="{100+64*math.cos(a):.1f}" y2="{100+64*math.sin(a):.1f}" stroke="{INK}" stroke-width="{5 if i%3==0 else 3.4}" stroke-linecap="round"/>'
    # no lugar do 12, um coração
    s += f'<path transform="translate(100 46) scale(.62)" d="M0,13 C-20,-1 -17,-17 -7,-17 C-3,-17 0,-13 0,-10 C0,-13 3,-17 7,-17 C17,-17 20,-1 0,13 Z" fill="{TERRA}"/>'
    return render(400, 400, svg(400, 400, s, '0 0 200 200'))

def relogio(minutos):
    """minutos antes da meia-noite (0 = meia-noite)"""
    im = CLOCK.copy(); SS = 2
    lay = Image.new('RGBA', (400*SS, 400*SS), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay); c = 200*SS
    for ang, ln, wd, col in [(-90 - minutos*.5, 60, 13, INK), (-90 - minutos*6, 86, 9, TERRA)]:
        a = math.radians(ang); x, y = c+ln*SS*math.cos(a), c+ln*SS*math.sin(a); w = wd*SS
        x0, y0 = c-16*SS*math.cos(a), c-16*SS*math.sin(a)
        dr.line([(x0, y0), (x, y)], fill=rgb(col)+(255,), width=w)
        for px, py in [(x, y), (x0, y0)]: dr.ellipse([px-w/2, py-w/2, px+w/2, py+w/2], fill=rgb(col)+(255,))
    dr.ellipse([c-13*SS]*2+[c+13*SS]*2, fill=rgb(INK)+(255,))
    im.alpha_composite(lay.resize((400, 400), Image.LANCZOS))
    return im

# ------------------------------------------------------------- carta manuscrita
PW, PH, LINE0, STEP = 740, 1034, 114, 58
def base(k): return LINE0 + STEP*k
def hline(text, k, size, color, x=124, rot=None, dy=None):
    r = random.Random(k*31 + len(text))
    rot = r.uniform(-.8, .5) if rot is None else rot; dy = r.uniform(-3, 1) if dy is None else dy
    x += r.uniform(-3, 4); top = base(k) - 1.30*size - 4 + dy
    return f'<div class="hw" style="left:{x:.1f}px;top:{top:.1f}px;font-size:{size}px;line-height:{2.15*size:.1f}px;color:{color};transform:rotate({rot:.2f}deg)">{text}</div>'

def bez(segs, n=24):
    pts = []
    for a, b, c, d in segs:
        for i in range(n):
            t = i/n
            pts.append(tuple((1-t)**3*a[j]+3*(1-t)**2*t*b[j]+3*(1-t)*t*t*c[j]+t**3*d[j] for j in (0, 1)))
    return pts + [segs[-1][3]]

def caneta(pts, wd, color, seed=7, fim=.12):
    """Traço único de caneta: largura varia e afina no começo e no fim. Devolve camada e linha."""
    rnd = random.Random(seed); n = len(pts); le, ri = [], []
    pts = [(x+rnd.uniform(-.3, .3), y+rnd.uniform(-.3, .3)) for x, y in pts]
    for i, (x, y) in enumerate(pts):
        x0, y0 = pts[max(i-1, 0)]; x1, y1 = pts[min(i+1, n-1)]
        dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1; u = i/(n-1)
        w = wd*(1+.25*math.sin(u*9.5))*min(1, u/.06+.15)*min(1, (1-u)/fim+.15)
        le.append((x-dy/L*w, y+dx/L*w)); ri.append((x+dy/L*w, y-dx/L*w))
    poly = ' '.join(f'{x:.2f},{y:.2f}' for x, y in le+ri[::-1])
    return render(PW, PH, svg(PW, PH, f'<polygon points="{poly}" fill="{color}" stroke="{color}" stroke-width=".6" stroke-linejoin="round"/>')), pts

def tempo_linha(im, lin):
    from scipy.spatial import cKDTree
    al = np.asarray(im.getchannel('A')).astype(np.float32)/255
    yy, xx = np.mgrid[0:al.shape[0], 0:al.shape[1]]
    _, idx = cKDTree(np.array(lin)).query(np.c_[xx.ravel(), yy.ravel()])
    return al, (idx/(len(lin)-1)).reshape(al.shape).astype(np.float32), 90

def tempo_traco(img):
    """Ordem do traço: segue o esqueleto de cada letra; pingos e acentos vêm depois da palavra."""
    from skimage.morphology import skeletonize
    from scipy import ndimage as ndi
    al = np.asarray(img.getchannel('A')).astype(np.float32)/255
    lab, n = ndi.label(skeletonize(al > .35), structure=np.ones((3, 3)))
    comps = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        ys, xs = np.nonzero(lab[sl] == i); ys = ys+sl[0].start; xs = xs+sl[1].start
        comps.append(dict(n=len(xs), x0=xs.min(), x1=xs.max(), xc=xs.mean(), pts=set(zip(ys.tolist(), xs.tolist()))))
    big = sorted([c for c in comps if c['n'] >= 30], key=lambda c: c['x0']); small = [c for c in comps if c['n'] < 30]
    order = []
    for c in big:
        order.append(c)
        for s in small:
            if c['x0']-4 <= s['xc'] <= c['x1']+4 and not s.get('u'): s['u'] = 1; order.append(s)
    order += [s for s in small if not s.get('u')]
    T = np.full(al.shape, np.nan, np.float32); t = 0
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for c in order:
        pts = c['pts']; ends = [p for p in pts if sum((p[0]+a, p[1]+b) in pts for a, b in nb) == 1]
        stack = [min(ends or pts, key=lambda p: (p[1], p[0]))]; seen = set()
        while stack:
            p = stack.pop()
            if p in seen: continue
            seen.add(p); T[p] = t; t += 1
            nx = [(p[0]+a, p[1]+b) for a, b in nb if (p[0]+a, p[1]+b) in pts and (p[0]+a, p[1]+b) not in seen]
            nx.sort(key=lambda q: -q[1]); stack.extend(nx)
        t += 14
    _, (iy, ix) = ndi.distance_transform_edt(np.isnan(T), return_indices=True)
    return al, T[iy, ix]/max(t, 1), t

DESEJOS = ['muita saúde', 'tempo com quem você ama', 'coragem para recomeçar', 'motivos para festejar']
W0, W1, TICK0, TICKD, W2, W3 = 4.25, 9.85, 10.0, .25, 10.95, 13.05
HEART = (13.15, 13.75); FINAL = 14.0
def montar_carta():
    lines = ''.join(f'<div class="abs" style="left:0;top:{y}px;width:{PW}px;height:2px;background:#F0E6D6"></div>' for y in range(LINE0, PH-10, STEP))
    paper = render(PW, PH, f'<div class="abs" style="left:0;top:0;width:{PW}px;height:{PH}px;border-radius:22px;background:{PAPER};overflow:hidden">{lines}<div class="abs" style="left:92px;top:0;width:3px;height:{PH}px;background:#F0CDBF"></div></div>')
    p1, p2, ticks = [], [], []
    def txt(lst, *a, **k): im = render(PW, PH, hline(*a, **k)); lst.append((im, tempo_traco(im)))
    def risco(lst, pts, wd, col, **k):
        im, lin = caneta(pts, wd, col, **k); lst.append((im, tempo_linha(im, lin)))
    txt(p1, 'Para você,', 0, 36, TERRA)
    txt(p1, 'Feliz Ano Novo!', 2, 66, TERRA, x=122, rot=-2.0, dy=-2)
    y = base(2)
    risco(p1, bez([((132, y+20), (260, y+9), (450, y+25), (618, y+4))], 60), 3.6, MUST)
    txt(p1, 'Eu desejo que o seu 2027 tenha', 4, 32, INK, x=122)
    for i, d in enumerate(DESEJOS):
        y = base(5+i); r = random.Random(i+3); j = lambda: r.uniform(-2, 2)
        q = [(130+j(), y-31+j()), (128+j(), y-3+j()), (158+j(), y-4+j()), (157+j(), y-32+j()), (127+j(), y-30+j())]
        cx = [((a[0], a[1]), (lerp(a[0], b[0], .33)+j()*.6, lerp(a[1], b[1], .33)+j()*.6), (lerp(a[0], b[0], .66)+j()*.6, lerp(a[1], b[1], .66)+j()*.6), b) for a, b in zip(q, q[1:])]
        risco(p1, bez(cx, 14), 1.7, INK, seed=i)
        txt(p1, d, 5+i, 33, INK, x=182, rot=r.uniform(-.7, .2))
        im, lin = caneta(bez([((131, y-21), (136, y-14), (140, y-9), (144, y-5)), ((144, y-5), (152, y-24), (164, y-41), (178, y-52))], 20), 3.4, TERRA_L, seed=i+20, fim=.2)
        ticks.append((im, tempo_linha(im, lin)))
    txt(p2, 'Obrigada por caminhar', 10, 34, INK); txt(p2, 'comigo em 2026.', 11, 34, INK)
    txt(p2, 'com carinho,', 12, 32, BROWN, x=156)
    txt(p2, 'Luiza', 14, 74, TERRA, x=190, rot=-5, dy=-6)
    hx, hy, th, sc = 452, base(14)-42, math.radians(-6), .88
    c = bez([((0, 36), (-10, 26), (-30, 14), (-30, -2)), ((-30, -2), (-30, -18), (-8, -22), (-1, -6)), ((-1, -6), (6, -23), (31, -21), (30, -3)), ((30, -3), (29, 14), (12, 26), (1, 38)), ((1, 38), (0, 41), (-2, 43), (-6, 46))])
    heart = []; risco(heart, [(hx+sc*(x*math.cos(th)-y*math.sin(th)), hy+sc*(x*math.sin(th)+y*math.cos(th))) for x, y in c], 2.3, TERRA)
    sched = []
    for lst, a, b in [(p1, W0, W1), (p2, W2, W3)]:
        gap = .06; tot = sum(d[2] for _, d in lst); span = b-a-gap*(len(lst)-1); t = a
        for im, d in lst: k = span*d[2]/tot; sched.append((im, d, t, t+k)); t += k+gap
    for i, (im, d) in enumerate(ticks): sched.append((im, d, TICK0+i*TICKD, TICK0+i*TICKD+.18))
    sched.append((*heart[0], *HEART))
    out = []
    for im, (al, T, ln), a, b in sched:   # recorta cada camada na sua caixa, para ir mais rápido
        bb = im.getchannel('A').getbbox(); s = np.s_[bb[1]:bb[3], bb[0]:bb[2]]
        cor = Image.new('RGB', (PW, PH), (0, 0, 0)); cor.paste(im.convert('RGB'))
        out.append((im.crop(bb), al[s], T[s], a, b, bb[:2]))
    return paper, out

def desenha(cv, item, t, soft=.02):
    im, al, T, a, b, pos = item; p = prog(t, a, b)
    if p <= 0: return
    if p >= 1: cv.alpha_composite(im, pos); return
    k = np.clip((p*(1+soft)-T)/soft, 0, 1); l = im.copy(); l.putalpha(Image.fromarray((al*k*255).astype(np.uint8))); cv.alpha_composite(l, pos)

# ------------------------------------------------------------- fogos, confete, vela de faísca
# (x, y, raio, início, cor, nº raios)
FOGOS = [(540, 510, 200, 2.02, MUST, 20), (215, 590, 200, 2.32, CORAL, 16), (880, 560, 215, 2.55, SAGE, 18), (330, 395, 130, 2.85, CREAM, 14),
         (150, 1680, 165, 14.05, CORAL, 16), (930, 1640, 175, 14.3, MUST, 18), (165, 255, 130, 14.55, SAGE, 14), (905, 235, 115, 14.85, CORAL, 14),
         (520, 1720, 130, 15.1, SAGE, 14), (170, 1680, 150, 15.9, MUST, 16), (930, 1660, 165, 16.3, CORAL, 16), (165, 235, 135, 16.1, SAGE, 14), (890, 205, 125, 16.4, MUST, 14)]
def fogo(cv, x, y, R, t0, cor, n, t):
    u = t-t0
    if u < 0 or u > 1.75: return
    SS = 2; m = int(R*1.12)+8; im = Image.new('RGBA', (2*m*SS, 2*m*SS), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); c = m*SS
    ro = out_cubic(clamp(u/.7)); ri = out_cubic(clamp((u-.22)/.95)); fade = 1-in_out(prog(u, 1.05, 1.75))
    col = rgb(cor)+(255,); wd = max(3, R*.034)*SS
    for i in range(n):
        a = 2*math.pi*i/n + x*.01; k = (1 if i % 2 == 0 else .74)*R*SS
        r1, r0 = k*.82*ro, k*(.16+.66*ri)*ro
        if r1-r0 > 2:
            p0 = (c+r0*math.cos(a), c+r0*math.sin(a)); p1 = (c+r1*math.cos(a), c+r1*math.sin(a))
            dr.line([p0, p1], fill=col, width=int(wd))
            for p in (p0, p1): dr.ellipse([p[0]-wd/2, p[1]-wd/2, p[0]+wd/2, p[1]+wd/2], fill=col)
        rr = k*(.82+.16*ri)*ro + wd*1.2; q = wd*.72*(1-.75*prog(u, .8, 1.6)); px, py = c+rr*math.cos(a), c+rr*math.sin(a) + 14*SS*max(0, u-.6)**2
        dr.ellipse([px-q, py-q, px+q, py+q], fill=rgb(CREAM if cor != CREAM else MUST)+(255,))
    im = im.resize((2*m, 2*m), Image.LANCZOS); place(cv, im, x, y, 0, 1, fade)

def confete(cv, t, t0, x0, y0, n, seed, vy, vx, vida):
    u = t-t0
    if u <= 0 or u > vida: return
    r = random.Random(seed); dr = ImageDraw.Draw(cv)
    for i in range(n):
        ang = r.uniform(-1, 1); v = r.uniform(.45, 1); cor = r.choice([MUST, CORAL, SAGE, CREAM, TERRA_L]); sz = r.uniform(8, 15); w = r.uniform(3, 8); ph = r.uniform(0, 6)
        dg = 1.5   # arrasto do ar
        k = (1-math.exp(-dg*u))/dg
        x = x0+ang*vx*v*k + 14*math.sin(u*3+ph); y = y0-vy*v*k + 330*(u-k)
        if y > H+30: continue
        a = ph+u*w*.6; fl = abs(math.cos(u*w+ph))*.85+.15; c, s = math.cos(a), math.sin(a); hw, hh = sz, sz*.55*fl
        if i % 4 == 0: dr.ellipse([x-sz*.5, y-sz*.5*fl, x+sz*.5, y+sz*.5*fl], fill=rgb(cor)+(255,))
        else: dr.polygon([(x+px*c-py*s, y+px*s+py*c) for px, py in [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]], fill=rgb(cor)+(255,))

def chuva(cv, t):
    # chuva leve de confete atrás do logo e da carta, só no fim
    u = t-FINAL
    if u <= 0: return
    r = random.Random(8); dr = ImageDraw.Draw(cv)
    for i in range(44):
        x0, y0, v, ph, w, sz = r.uniform(10, W-10), r.uniform(-900, -20), r.uniform(300, 430), r.uniform(0, 6), r.uniform(3, 6), r.uniform(8, 14)
        cor = r.choice([MUST, CORAL, SAGE, CREAM, TERRA_L]); x, y = x0+16*math.sin(u*2.4+ph), y0+v*u
        if not -20 < y < 1500: continue
        a = ph+u*w*.5; fl = abs(math.cos(u*w+ph))*.85+.15; c, s = math.cos(a), math.sin(a)
        dr.polygon([(x+px*c-py*s, y+px*s+py*c) for px, py in [(-sz, -sz*.55*fl), (sz, -sz*.55*fl), (sz, sz*.55*fl), (-sz, sz*.55*fl)]], fill=rgb(cor)+(255,))

def vela_base():
    """Vela de faísca (estrelinha) com lacinho; ponta em (230, 60)."""
    s = f'<line x1="78" y1="392" x2="226" y2="66" stroke="{SAND_D}" stroke-width="7" stroke-linecap="round"/>'
    s += f'<line x1="150" y1="233" x2="226" y2="66" stroke="{BROWN}" stroke-width="15" stroke-linecap="round"/>'
    s += (f'<g transform="translate(116 308) rotate(24)"><path d="M0,4 C-10,34 -26,52 -40,70 L-22,70 L-14,84 C-2,58 4,30 4,4 Z" fill="{TERRA}"/><path d="M0,4 C8,36 22,52 34,74 L18,72 L8,86 C0,58 -4,30 -4,4 Z" fill="{CORAL}"/>'
          f'<path d="M0,0 C-20,-34 -62,-34 -58,-2 C-56,28 -20,22 0,0 Z" fill="{CORAL}"/><path d="M0,0 C20,-34 62,-34 58,-2 C56,28 20,22 0,0 Z" fill="{CORAL}"/>'
          f'<path d="M-6,0 C-22,-18 -46,-18 -44,-2 C-42,12 -20,12 -6,0 Z" fill="{TERRA}"/><path d="M6,0 C22,-18 46,-18 44,-2 C42,12 20,12 6,0 Z" fill="{TERRA}"/><rect x="-12" y="-12" width="24" height="25" rx="8" fill="{CORAL}"/></g>')
    return render(300, 460, svg(300, 460, s))

def faiscas(cv, x, y, t, liga):
    if liga <= 0: return
    SS = 2; m = 150; im = Image.new('RGBA', (2*m*SS, 2*m*SS), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); c = m*SS
    for camada in range(2):   # duas levas alternadas, cada raio cresce e some
        f = t*7 + camada*.5; q = int(f); u = f-q; r = random.Random(q*7+camada*991)
        for i in range(15):
            a = 2*math.pi*(i+r.uniform(-.4, .4))/15; R = r.uniform(58, 122)*SS*liga; cor = r.choice([MUST, MUST, CREAM, CORAL])
            r1 = R*out_cubic(u); r0 = max(16*SS*liga, R*(u**2.2)); w = (4.6 if i % 2 else 3.4)*SS
            if r1 > r0: dr.line([(c+r0*math.cos(a), c+r0*math.sin(a)), (c+r1*math.cos(a), c+r1*math.sin(a))], fill=rgb(cor)+(255,), width=int(w))
            if i % 3 == 0:
                px, py, z = c+(r1+9*SS)*math.cos(a), c+(r1+9*SS)*math.sin(a), 8*SS*(1-u*.6)*liga
                dr.polygon([(px, py-z), (px+z*.28, py-z*.28), (px+z, py), (px+z*.28, py+z*.28), (px, py+z), (px-z*.28, py+z*.28), (px-z, py), (px-z*.28, py-z*.28)], fill=rgb(cor)+(255,))
    z = (17+3*math.sin(t*31))*SS*liga; dr.ellipse([c-z, c-z, c+z, c+z], fill=rgb(MUST)+(255,)); z *= .6; dr.ellipse([c-z, c-z, c+z, c+z], fill=rgb(PAPER)+(255,))
    cv.alpha_composite(im.resize((2*m, 2*m), Image.LANCZOS), (int(x-m), int(y-m)))

STARS = [(300, 455, 24, .4), (842, 200, 22, 1.8), (985, 385, 18, 2.9), (62, 420, 20, 1.1), (60, 1310, 22, 2.2), (1005, 1190, 26, .2), (930, 1010, 18, 1.3), (255, 180, 16, 2.5), (560, 130, 16, .9), (50, 760, 18, 1.6)]
def estrela(dr, x, y, z, cor):
    dr.polygon([(x, y-z), (x+z*.24, y-z*.24), (x+z, y), (x+z*.24, y+z*.24), (x, y+z), (x-z*.24, y+z*.24), (x-z, y), (x-z*.24, y-z*.24)], fill=cor)

# ------------------------------------------------------------- monta tudo uma vez
def preparar():
    global BG, BACK, FRONT, CLOCK, PAPERIM, SCHED, VELA, BRAND, VENHA, SOMBRA, STARIM
    BG = cenario(); BACK, FRONT = envelope(); CLOCK = relogio_base(); PAPERIM, SCHED = montar_carta(); VELA = vela_base()
    BRAND = render(460, 90, f'<div style="font-family:Sora;font-weight:700;font-size:35px;color:{CREAM};text-align:center;line-height:90px"><img src="file://{A}/ks-cream.png" style="width:58px;vertical-align:-14px;margin-right:13px">Kifer Saúde</div>')
    im = render(820, 190, f'<div class="hw" style="left:0;width:820px;text-align:center;font-size:66px;line-height:190px;color:{MUST}">Que venha 2027!</div>')
    al, T, _ = tempo_traco(im); VENHA = (im, al, T, FINAL+.1, FINAL+1.15, (0, 0))
    SOMBRA = Image.new('RGBA', PAPERIM.size, SHADOW); SOMBRA.putalpha(PAPERIM.getchannel('A'))
    STARIM = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); estrela(ImageDraw.Draw(STARIM), 80, 80, 78, rgb(MUST)+(255,)); STARIM = STARIM.resize((80, 80), Image.LANCZOS)

MIDNIGHT = 2.0; A0, A1, S0, S1, F0, F1 = 2.35, 2.95, 2.95, 3.55, 3.55, 4.2
CX, CY, CROT = 472, 884, -3.5             # posição final da carta
KX, KY = 784, 1346                        # relógio no canto da carta
def frame(t):
    cv = BG.copy()
    for x, y, z, ph in STARS:
        place(cv, STARIM, x, y, 0, z/40*(.75+.25*math.sin(t*2.4+ph*2))*out_back(prog(t, .1+ph*.12, .6+ph*.12)))
    for f in FOGOS: fogo(cv, *f, t)
    chuva(cv, t)
    # envelope
    pe = out_cubic(prog(t, .1, .95)); pm = in_out(prog(t, F0, F1))
    ex, ey, er = lerp(540, 800, pm), lerp(lerp(2200, 1000, pe), 1160, pm), lerp(lerp(10, -3, pe), 9, pm)
    pulo = 14*math.sin(math.pi*prog(t, MIDNIGHT, MIDNIGHT+.28)); ey -= pulo
    ay = lerp(230, -230, in_out(prog(t, A0, A1))); fl, FH = aba(ay)
    carta = None
    if t > S0-1:
        carta = PAPERIM.copy()
        for it in SCHED: desenha(carta, it, t)
    SA = .5; loc = BACK.copy()
    if ay < 0: loc.alpha_composite(fl, (0, UP-FH))
    if carta is not None and t < F0:
        sm = carta.resize((int(PW*SA), int(PH*SA)), Image.LANCZOS); ly = lerp(345, -205, in_out(prog(t, S0, S1)))+UP
        clip = Image.new('RGBA', loc.size, (0, 0, 0, 0)); clip.alpha_composite(sm, (int(320-sm.width/2), int(ly-sm.height/2)))
        m = Image.new('L', loc.size, 0); ImageDraw.Draw(m).rectangle([0, 0, 640, UP+410], fill=255)
        clip.putalpha(Image.composite(clip.getchannel('A'), Image.new('L', loc.size, 0), m)); loc.alpha_composite(clip)
    loc.alpha_composite(FRONT)
    if ay >= 0: loc.alpha_composite(fl, (0, UP-FH))
    confete(cv, t, 2.62, 540, 900, 80, 11, 1550, 1150, 4.5)   # estoura por trás do envelope
    rr = math.radians(er); dyc = (420+UP)/2-(UP+210)
    place(cv, loc, ex-dyc*math.sin(rr), ey+dyc*math.cos(rr), er)
    if t >= F0:
        v = -205-210; r3 = math.radians(-3); sx, sy = 540-v*math.sin(r3), 1000+v*math.cos(r3)
        cx, cy, rot, sc = lerp(sx, CX, pm), lerp(sy, CY, pm), lerp(-3, CROT, pm), lerp(SA, 1, pm)
        place(cv, SOMBRA, cx+lerp(2, 15, pm), cy+lerp(3, 19, pm), rot, sc, .7*clamp(pm*2))
        place(cv, carta, cx, cy, rot, sc)
    # vela de faísca no canto da carta, inteira dentro da tela
    pg = prog(t, 3.95, 4.6)
    if pg > 0:
        k = out_back(pg, 1.3); sw = 1.0*math.sin((t-4.6)*1.6)*clamp(t-4.4); rot = lerp(-18, 3, k)+sw; sc = lerp(.7, 1, k); vx, vy = lerp(940, 872, out_cubic(pg)), lerp(600, 650, out_cubic(pg))
        place(cv, VELA, vx, vy, rot, sc, clamp(pg*3))
        th = math.radians(rot); dx, dy = (228-150)*sc, (60-230)*sc
        faiscas(cv, vx+dx*math.cos(th)-dy*math.sin(th), vy+dx*math.sin(th)+dy*math.cos(th), t, out_back(prog(t, 4.6, 5.0), 2))
    # relógio: lacre do envelope, bate meia-noite e salta para o canto
    tk = [1.0, 1.2, 1.4, 1.6, 1.8, 2.0]; mn = 25.0
    for a in tk: mn -= (25/6)*out_back(prog(t, a-.09, a+.03), 2)
    pj = prog(t, MIDNIGHT+.12, MIDNIGHT+.85); th = math.radians(er); lx, ly = 0, 205-210
    kx, ky = ex-ly*math.sin(th), ey+ly*math.cos(th)
    if pj > 0:
        q = in_out(pj); kx, ky = lerp(540, KX, q), lerp(995, KY, q)-230*math.sin(math.pi*q)
    bate = math.sin(math.pi*prog(t, MIDNIGHT-.02, MIDNIGHT+.24))*.28 + math.sin(math.pi*prog(t, FINAL-.02, FINAL+.3))*.16
    toque = 0 if t > 2 else .035*max([math.sin(math.pi*prog(t, a, a+.12)) for a in tk[:-1]])
    place(cv, relogio(mn), kx, ky, er*(1-in_out(pj))+lerp(0, 356, in_out(pj)), (lerp(.42, .5, in_out(pj)))*(1+bate+toque))
    for t0, x, y in [(MIDNIGHT, 540, 995), (FINAL, KX, KY)]:
        pr = prog(t, t0+.02, t0+.7)
        if 0 < pr < 1:
            r = lerp(90, 230, out_cubic(pr)); m = 240; ring = Image.new('RGBA', (4*m, 4*m), (0, 0, 0, 0))
            ImageDraw.Draw(ring).ellipse([2*m-2*r, 2*m-2*r, 2*m+2*r, 2*m+2*r], outline=rgb(MUST)+(255,), width=int(2*lerp(9, 2, pr))); place(cv, ring.resize((2*m, 2*m), Image.LANCZOS), x, y, 0, 1, 1-pr)
    if t > VENHA[3]:
        l = Image.new('RGBA', VENHA[0].size, (0, 0, 0, 0)); desenha(l, VENHA, t); place(cv, l, 480, 1526, -3)
    pb = out_cubic(prog(t, .15, .8)); place(cv, BRAND, 540, 262+lerp(16, 0, pb), 0, 1, pb)
    return cv.convert('RGB')

def _f(i): return frame(i/FPS).tobytes()
if __name__ == '__main__':
    preparar()
    if len(sys.argv) > 1:
        def _p(s): frame(float(s)).save(f'{B}/f-{s}.png')
        with Pool(4) as p: p.map(_p, sys.argv[1:])
        raise SystemExit
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(_f, range(int(FPS*DUR)), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); assert ff.wait() == 0; print('ok', OUT)
