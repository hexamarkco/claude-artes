"""Ferramentas para desenhar vídeo quadro a quadro com skia e harfbuzz. 1080 x 1920, 30 quadros por segundo.

Um vídeo é uma função draw(c, t): recebe a tela e o segundo, e desenha aquele instante.
Não há estado entre quadros. Tudo é calculado a partir de t, por isso dá para ver qualquer instante sem gerar o resto.

    import sys, pathlib
    raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
    sys.path.insert(0, str(raiz / '.claude/skills/videos-reels/scripts'))
    from cena import *
    DUR = 24.0
    def draw(c, t): ...
    def trilha(S): ...
    def capa(c): ...
    if __name__ == '__main__': rodar(__file__, draw, DUR, trilha, capa)

As funções são peças soltas. O roteiro, a metáfora e as cenas são seus.
"""
import math, os, pathlib, subprocess, sys
import numpy as np, skia, uharfbuzz as hb
from functools import lru_cache
from multiprocessing import Pool
RAIZ = next((p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir()), None)
if RAIZ is None: raise SystemExit('Não achei a pasta marca/. Rode de dentro do repositório claude-artes.')
_f = lambda n: str(RAIZ / 'marca/fontes' / n)
A = str(RAIZ / 'marca/logos') + '/'      # A + 'ks-cream.png', 'ks-rust.png' e 'ks-rust-tone.png'
F = {300: _f('Sora-300.ttf'), 400: _f('Sora-400.ttf'), 600: _f('Sora-600.ttf'), 700: _f('Sora-700.ttf'), 800: _f('Sora-800.ttf'),
     'p4': _f('Poppins-400.ttf'), 'p5': _f('Poppins-500.ttf'), 'p6': _f('Poppins-600.ttf'), 'mao': _f('HomemadeApple-Regular.ttf')}
TERRA, TERRA_L, TERRA_D, CREAM, SAND, SAND_D = '#842A12', '#9A3A1E', '#6E220E', '#F6F0E4', '#E4D2BA', '#D3BB9C'
MUST, DARK, BROWN, SAGE, CORAL, PAPER = '#E4BA72', '#2A180C', '#3B2216', '#94A98E', '#D9704C', '#FCF9F3'
W, H, FPS = 1080, 1920, 30

# ---------- tempo e curvas
def clamp(x): return max(0.0, min(1.0, x))
def pr(t, a, b):
    """progresso de 0 a 1 entre os segundos a e b"""
    return clamp((t-a)/(b-a))
# oc e oq freiam no fim, io acelera e freia, ob passa um pouco do ponto e volta
def oc(x): return 1-(1-x)**3
def oq(x): return 1-(1-x)**5
def io(x): return 4*x**3 if x < .5 else 1-(-2*x+2)**3/2
def ob(x, k=1.7): return 1+(k+1)*(x-1)**3+k*(x-1)**2
def lerp(a, b, x): return a+(b-a)*x
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def col(h, a=1.0): r, g, b = rgb(h); return skia.Color(r, g, b, int(255*clamp(a)))
def mix(a, b, x): return '#%02X%02X%02X' % tuple(int(lerp(p, q, x)) for p, q in zip(rgb(a), rgb(b)))
def P(h, a=1.0, sw=None, cap=True, blur=0):
    p = skia.Paint(AntiAlias=True, Color=col(h, a))
    if sw is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(sw)
        if cap: p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p

@lru_cache(None)
def face(w):
    return skia.Typeface.MakeFromFile(F[w]), hb.Font(hb.Face(hb.Blob.from_file_path(F[w])))
@lru_cache(4096)
def shape(s, w):
    _, f = face(w); b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(f, b)
    u = f.face.upem; return tuple(g.codepoint for g in b.glyph_infos), tuple(p.x_advance/u for p in b.glyph_positions)
def tw(s, size, w=800, tr=-.03): a = shape(s, w)[1]; return (sum(a)+tr*(len(a)-1))*size
def tx(c, s, x, y, size, w=800, color=CREAM, tr=-.03, al='l', a=1.0):
    """Texto com kerning. y é a linha de base. Devolve a largura."""
    if a <= 0 or not s: return 0
    g, ad = shape(s, w); wd = tw(s, size, w, tr)
    x -= {'l': 0, 'c': wd/2, 'r': wd}[al]; xs, cx = [], 0
    for d in ad: xs.append(skia.Point(cx, 0)); cx += (d+tr)*size
    f = skia.Font(face(w)[0], size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); f.setHinting(skia.FontHinting.kNone)
    c.drawTextBlob(skia.TextBlob.MakeFromPosText(bytes(np.array(g, dtype=np.uint16).tobytes()), xs, f, skia.TextEncoding.kGlyphID), x, y, P(color, a))
    return wd
def sobe(c, s, x, y, size, k, **kw):
    """Linha que sobe de trás de uma máscara, k de 0 a 1."""
    if k <= 0: return
    c.save(); c.clipRect(skia.Rect(-50, y-size*1.02, W+50, y+size*.30), True); tx(c, s, x, y+(1-oq(k))*size*1.3, size, **kw); c.restore()
def rr(c, x, y, w, h, r, p): c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, p)
def linha(c, pts, p):
    q = skia.Path(); q.moveTo(*pts[0])
    for a in pts[1:]: q.lineTo(*a)
    c.drawPath(q, p)
def parte(path, k, k0=0.0):
    """Trecho de um traço, de k0 a k."""
    m = skia.PathMeasure(path, False); o = skia.Path(); L = m.getLength(); m.getSegment(L*k0, L*k, o, True); return o
def ponta(path, k):
    m = skia.PathMeasure(path, False); r = m.getPosTan(m.getLength()*k); return r[0]
@lru_cache(None)
def img(n): return skia.Image.open(n)
def fig(c, n, cx, cy, w, a=1.0, rot=0, tint=None):
    i = img(n); h = w*i.height()/i.width(); p = skia.Paint(AntiAlias=True, Alphaf=clamp(a))
    if tint: p.setColorFilter(skia.ColorFilters.Blend(col(tint), skia.BlendMode.kSrcIn))
    c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawImageRect(i, skia.Rect.MakeXYWH(-w/2, -h/2, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()
def cruz(c, x, y, r, p):
    q = r*.36; pa = skia.Path(); pa.addRoundRect(skia.Rect(x-q, y-r, x+q, y+r), q*.45, q*.45); pa.addRoundRect(skia.Rect(x-r, y-q, x+r, y+q), q*.45, q*.45); c.drawPath(pa, p)
def assina(c, y, cor, a=1.0, al='l', x=80):
    fig(c, A+'ks-cream.png', x+34, y-10, 68, a, tint=cor); tx(c, '@kifer.saude', x+88, y, 32, 'p6', cor, 0, a=a)

def quadro(fn, t):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(col(DARK)); fn(c, t); return s
def _q(a): fn, t = a; return quadro(fn, t).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].tobytes()
def gravar(fn, dur, out):
    n = int(round(dur*FPS))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(max(2, min(8, os.cpu_count() or 2))) as p:
        for b in p.imap(_q, [(fn, i/FPS) for i in range(n)], 4): ff.stdin.write(b)
    ff.stdin.close(); assert ff.wait() == 0; print('ok', out, n)
def folha(fn, ts, out, cols=8, esc=.25):
    from PIL import Image
    ims = [Image.fromarray(quadro(fn, t).toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB').resize((int(W*esc), int(H*esc)), Image.LANCZOS) for t in ts]
    w, h = ims[0].size; r = -(-len(ims)//cols); S = Image.new('RGB', (cols*w+(cols-1)*8, r*h+(r-1)*8), 'white')
    for i, m in enumerate(ims): S.paste(m, ((i % cols)*(w+8), (i//cols)*(h+8)))
    S.save(out, quality=88)

# ---------- mais peças
def campo(c, t, t0, y, s, vel=14, escuro=True, x0=80, w=850):
    """Campo de comentário que digita s a partir de t0."""
    b = pr(t, t0, t0+.3)
    if not b: return
    y += 20*(1-oc(b)); c.drawCircle(x0+42, y, 42, P(CREAM, b)); fig(c, A+'ks-rust.png', x0+42, y, 54, b); rr(c, x0+104, y-46, w-104, 92, 46, P(CREAM, b))
    n = int(max(0, min(len(s), (t-t0-.35)*vel))); wd = tx(c, s[:n], x0+142, y+15, 42, 'p5', BROWN, 0, a=b) if n else 0
    if int(t*2.6) % 2 == 0 or n < len(s): linha(c, [(x0+148+wd, y-20), (x0+148+wd, y+20)], P(CORAL, b, 5))
    k = pr(t, t0+.4+len(s)/vel, t0+.7+len(s)/vel); pu = 1+.10*max(0, math.sin((t-t0)*6))*k; c.save(); c.translate(x0+w-56, y); c.scale(pu, pu); c.drawCircle(0, 0, 36, P(TERRA, b))
    z = skia.Path(); z.moveTo(-13, -15); z.lineTo(19, 0); z.lineTo(-13, 15); z.lineTo(-6, 0); z.close(); c.drawPath(z, P(CREAM, b)); c.restore()
def chave(t, ks, f=io):
    """Valor por quadros-chave [(tempo inicial, tempo final, valor)], a partir do primeiro valor."""
    v = ks[0][2]
    for a, b, x in ks[1:]:
        if t >= a: v = lerp(v, x, f(pr(t, a, b)))
    return v
def forma(pts):
    q = skia.Path(); q.moveTo(*pts[0])
    for p in pts[1:]: (q.lineTo if len(p) == 2 else q.quadTo if len(p) == 4 else q.cubicTo)(*p)
    q.close(); return q
def sombra(c, q, dx=10, dy=16, a=.28, blur=14, cor='#170C05'): c.save(); c.translate(dx, dy); c.drawPath(q, P(cor, a, blur=blur)); c.restore()

SEGURO = (450, 1490)     # faixa vertical da capa que sobrevive aos cortes 3:4 e quadrado do feed
def _pil(s):
    from PIL import Image
    return Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB')
def ver_capa(arq, out):
    """capa inteira com as linhas de corte, grade 3:4 e quadrado"""
    from PIL import Image, ImageDraw
    im = Image.open(arq).convert('RGB'); g = im.copy(); d = ImageDraw.Draw(g)
    for y in (240, 1680): d.line((0, y, W, y), fill='#00c8ff', width=6)
    for y in SEGURO: d.line((0, y, W, y), fill='#ff3b6b', width=6)
    S = Image.new('RGB', (1140, 700), 'white'); S.paste(g.resize((394, 700)), (0, 0)); S.paste(im.crop((0, 240, W, 1680)).resize((390, 520)), (410, 0)); S.paste(im.crop((0, 420, W, 1500)).resize((320, 320)), (815, 0)); S.save(out, quality=90)
def rodar(script, fn, dur, trilha, capa, nome=None):
    """python video.py folha [t1 t2 ...]   folha de quadros, rápida, para montar e revisar
python video.py quadro t               um quadro em tamanho real
python video.py capa                   só a capa e os cortes dela
python video.py som                    refaz só o som sobre o vídeo já gerado
python video.py tudo                   vídeo, som, capa e folha de revisão
capa é uma função capa(c) que desenha a capa própria, ou um número com o segundo do vídeo."""
    aqui = pathlib.Path(script).resolve(); nome = nome or aqui.stem.removeprefix('video-'); m = sys.argv[1] if len(sys.argv) > 1 else ''
    d = aqui.parent.parent if aqui.parent.name == 'fonte' else aqui.parent / 'saida'; r = (aqui.parent if aqui.parent.name == 'fonte' else d) / '_conferir'; r.mkdir(parents=True, exist_ok=True)
    fv, fc, mudo = str(d / f'video-{nome}.mp4'), str(d / f'capa-{nome}.jpg'), str(r / f'{nome}-mudo.mp4')
    if m == 'folha': folha(fn, [float(x) for x in sys.argv[2:]] or [i*dur/16 for i in range(16)], str(r / f'{nome}-folha.jpg')); return print(r / f'{nome}-folha.jpg')
    if m == 'quadro': t = float(sys.argv[2]); q = r / f'{nome}-{t:g}s.jpg'; _pil(quadro(fn, t)).save(q, quality=93); return print(q)
    if m not in ('tudo', 'som', 'capa'): return print(rodar.__doc__)
    f = (lambda c, t: capa(c)) if callable(capa) else fn
    _pil(quadro(f, 0 if callable(capa) else capa)).save(fc, quality=94); ver_capa(fc, r / f'{nome}-capa-cortes.jpg'); print(fc)
    if m == 'capa': return
    if m == 'tudo': gravar(fn, dur, mudo)
    if not os.path.exists(mudo): raise SystemExit('Gere o vídeo primeiro com: tudo')
    import som; som.novo(dur); trilha(som); som.mixar(mudo, fv)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', fv, '-vf', f'fps=2,scale=200:-1,tile=12x{-(-int(dur*2)//12)}:padding=4', '-frames:v', '1', str(r / f'{nome}-revisao.jpg')])
    print('pronto:', fv)
