"""Plano sem navegador: desenha a mesma faixa só com Pillow (e fontTools para ícones e logos).

Nenhuma arte aprovada foi feita assim. É a saída para um ambiente que só tem Python, como a
execução de código de alguns chats. Serve para formas, foto, texto e ícones chapados.

    from faixa_pillow import *
    f = Faixa(5, [GO, TE, CR, SD, DD])            # uma cor por slide
    f.circulo(1010, 190, 96, CL)                  # coordenada da faixa inteira
    f.texto(X(1)+A, 900, 'Título em<br>duas linhas', 120, DD)   # devolve o y de baixo
    f.paragrafo(X(2)+A, 500, 'Texto que quebra sozinho.', 896, 38, TX)
    f.icone('heart', X(3)+540, 700, 300, TE)
    f.contato(X(5)+A, 900); f.assinatura(X(5)+A, 1218, GO, OF)
    f.salvar('kifer.saude/2027-05/meu-tema')
"""
import pathlib, re
from PIL import Image, ImageChops, ImageDraw, ImageFont
RAIZ = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir()); MARCA = RAIZ / 'marca'
W, H, A = 1080, 1350, 92; X = lambda i: (i - 1) * W
TE = '#872d13'; RU = '#b04a24'; CL = '#d9774a'; GO = '#e9c27a'; PS = '#f0cfc0'; CO = '#c98a63'
SD = '#e6d2ba'; CR = '#f2ebe3'; OF = '#fbf6ef'; DD = '#2e1a11'; TX = '#4a2a1e'; EB = '#1f110a'
FONTES = {'sora': 'Sora-{}.ttf', 'poppins': 'Poppins-{}.ttf', 'mao': 'HomemadeApple-Regular.ttf'}
def fonte(fam, peso, s): return ImageFont.truetype(str(MARCA / 'fontes' / FONTES[fam].format(peso)), int(round(s)))
def _contornos(d):
    from fontTools.pens.recordingPen import RecordingPen
    from fontTools.svgLib.path import parse_path
    q = RecordingPen(); parse_path(d, q); fim = []; at = []; u = (0, 0)
    for op, a in q.value:
        if op == 'moveTo':
            if len(at) > 2: fim.append(at)
            at = [a[0]]; u = a[0]
        elif op == 'lineTo': at.append(a[0]); u = a[0]
        elif op in ('curveTo', 'qCurveTo'):
            P = [u, *a]; n = len(P) - 1
            for k in range(1, 25):
                t = k / 24; B = [1, 1, 1] if n == 2 else [1]
                x = y = 0
                C = {1: [1, 1], 2: [1, 2, 1], 3: [1, 3, 3, 1]}[n]
                for j, (px, py) in enumerate(P): m = C[j] * (1 - t) ** (n - j) * t ** j; x += m * px; y += m * py
                at.append((x, y))
            u = a[-1]
    if len(at) > 2: fim.append(at)
    return fim
class Faixa:
    def __init__(s, n, cores):
        s.n = n; s.im = Image.new('RGB', (n * W, H), cores[0])
        for i, c in enumerate(cores): s.im.paste(c, (i * W, 0, (i + 1) * W, H))
    def _mascara(s, cx0, cy0, cx1, cy1, desenha, cor, so=None):
        """desenha em 3x numa máscara e cola a cor chapada, para a borda sair lisa. so=i prende ao slide i"""
        x0, y0, x1, y1 = max(0, int(cx0) - 4), max(0, int(cy0) - 4), min(s.n * W, int(cx1) + 5), min(H, int(cy1) + 5)
        if so: x0, x1 = max(x0, X(so)), min(x1, X(so) + W)
        if x1 <= x0 or y1 <= y0: return
        k = 3; m = Image.new('L', ((x1 - x0) * k, (y1 - y0) * k), 0); desenha(ImageDraw.Draw(m), lambda x, y: ((x - x0) * k, (y - y0) * k), k, m)
        s.im.paste(cor, (x0, y0, x1, y1), m.resize((x1 - x0, y1 - y0), Image.LANCZOS))
    def ret(s, x, y, w, h, cor, r=0, so=None): s._mascara(x, y, x + w, y + h, lambda d, p, k, m: d.rounded_rectangle([*p(x, y), *p(x + w, y + h)], r * k, 255), cor, so)
    def circulo(s, x, y, r, cor, so=None): s._mascara(x - r, y - r, x + r, y + r, lambda d, p, k, m: d.ellipse([*p(x - r, y - r), *p(x + r, y + r)], 255), cor, so)
    def poligono(s, P, cor, so=None): xs, ys = zip(*P); s._mascara(min(xs), min(ys), max(xs), max(ys), lambda d, p, k, m: d.polygon([p(*q) for q in P], 255), cor, so)
    def traco(s, P, cor, e, so=None):
        xs, ys = zip(*P)
        def f(d, p, k, m):
            Q = [p(*q) for q in P]; d.line(Q, 255, int(e * k), joint='curve')
            for a, b in (Q[0], Q[-1]): d.ellipse([a - e * k / 2, b - e * k / 2, a + e * k / 2, b + e * k / 2], 255)
        s._mascara(min(xs) - e, min(ys) - e, max(xs) + e, max(ys) + e, f, cor, so)
    def caminho(s, d_, x, y, esc, cor, so=None):
        """desenho SVG (atributo d) com o canto em x, y e a escala esc"""
        C = [[(x + a * esc, y + b * esc) for a, b in c] for c in _contornos(d_)]; T = [q for c in C for q in c]; xs, ys = zip(*T)
        def f(d, p, k, m):
            for c in C:
                t = Image.new('1', m.size, 0); ImageDraw.Draw(t).polygon([p(*q) for q in c], 1); m.paste(ImageChops.logical_xor(m.convert('1', dither=0), t).convert('L'))
        s._mascara(min(xs), min(ys), max(xs), max(ys), f, cor, so)
    def icone(s, nome, cx, cy, tam, cor, peso='fill', so=None):
        d = dict(l.rstrip('\n').split('\t') for l in open(MARCA / f'icones/phosphor-{peso}.tsv', encoding='utf8'))[nome]
        s.caminho(d, cx - tam / 2, cy - tam / 2, tam / 256, cor, so)
    def logo(s, arq, x, y, larg, cor, so=None):
        t = (MARCA / 'logos' / arq).read_text(encoding='utf8'); vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t)[1].split()]
        for d in re.findall(r'<path[^>]*? d="([^"]+)"', t, flags=re.S): s.caminho(d, x, y, larg / vb[2], cor, so)
    def _linha(s, x, y, t, f, cor, ls):
        d = ImageDraw.Draw(s.im)
        for i, c in enumerate(t): d.text((x, y), c, font=f, fill=cor, anchor='ls'); x += f.getlength(t[i:i + 2]) - (f.getlength(t[i + 1]) if i + 1 < len(t) else 0) + ls
        return x
    def largura(s, t, tam, peso=800, fam='sora', ls=None): f = fonte(fam, peso, tam); ls = (-.05 if fam == 'sora' else 0) * tam if ls is None else ls * tam; return f.getlength(t) + ls * (len(t) - 1)
    def texto(s, x, y, t, tam, cor, peso=800, fam='sora', lh=1.03, ls=None, al='l'):
        """y é o topo. <br> quebra linha. al l, c ou r em relação ao x. Devolve o y de baixo"""
        f = fonte(fam, peso, tam); l = (-.05 if fam == 'sora' else 0) if ls is None else ls
        for t_ in t.split('<br>'):
            w = s.largura(t_, tam, peso, fam, l); s._linha(x - (w / 2 if al == 'c' else w if al == 'r' else 0), y + tam * (lh / 2 + .36), t_, f, cor, l * tam); y += tam * lh
        return y
    def paragrafo(s, x, y, t, larg, tam, cor, peso=400, fam='poppins', lh=1.46, ls=None):
        L = []
        for par in t.split('<br>'):
            at = ''; ini = len(L)
            for p in par.split():
                n = (at + ' ' + p).strip()
                if at and s.largura(n, tam, peso, fam, ls) > larg: L.append(at); at = p
                else: at = n
            if L and at and ' ' not in at and ' ' in L[-1] and len(L) > ini: L[-1], ult = L[-1].rsplit(' ', 1); at = ult + ' ' + at   # sem palavra sozinha no fim
            L.append(at)
        return s.texto(x, y, '<br>'.join(L), tam, cor, peso, fam, lh, ls)
    def pagina(s, i, cor): s.texto(X(i) + W - A, 94, f'{i:02d} / {s.n:02d}', 23, cor, 600, ls=.1, al='r')
    def imagem(s, x, y, w, h, arq, foco=(.5, .5), so=None):
        """foto preenchendo a janela, sem distorcer. PNG com transparência entra recortado"""
        im = Image.open(arq); k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        a, b = round((im.width - w) * foco[0]), round((im.height - h) * foco[1]); im = im.crop((a, b, a + int(w), b + int(h))).convert('RGBA'); x, y = int(x), int(y)
        if so: e, d = max(0, X(so) - x), min(im.width, X(so) + W - x); im = im.crop((e, 0, d, im.height)); x += e
        s.im.paste(im, (x, y), im)
    def contato(s, x, y, t='Chama a Kifer no WhatsApp', sub='pelo link da bio.', w=896, fundo=OF):
        s.ret(x, y, w, 158, fundo, 28); s.circulo(x + 83, y + 79, 49, '#25a75a'); s.logo('whatsapp.svg', x + 54, y + 50, 58, '#ffffff')
        s.texto(x + 160, y + 33, t, 33, DD, 600, 'poppins', 1.4); s.texto(x + 160, y + 79, sub, 33, TX, 400, 'poppins', 1.4)
    def assinatura(s, x, y, cor, cor_texto): s.logo('kifer-ks.svg', x, y, 54, cor); s.texto(x + 70, y + 4, 'Kifer Saúde', 33, cor_texto, 600, ls=-.03)
    def salvar(s, pasta):
        import sys; sys.path.insert(0, str(pathlib.Path(__file__).parent)); from conferir import folha
        out = pathlib.Path(pasta); out.mkdir(parents=True, exist_ok=True); arq = []
        for i in range(s.n): f = out / f'{i+1:02d}.jpg'; s.im.crop((i * W, 0, (i + 1) * W, H)).save(f, quality=93, subsampling=0); arq.append(str(f))
        folha(arq); print('pronto:', out)
