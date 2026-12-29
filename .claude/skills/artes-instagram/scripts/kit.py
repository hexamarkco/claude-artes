"""Kit dos carrosséis. Uma faixa única de N x 1080 por 1350 px, em HTML, CSS e SVG, cortada no fim.

Uso em um post (guarde o script em <perfil>/<ano-mês>/<tema>/fonte/arte.py):

    import sys, pathlib
    raiz = next(p for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir())
    sys.path.insert(0, str(raiz/'.claude/skills/artes-instagram/scripts'))
    from kit import *
    N = 5
    o  = chao(1, GO) + chao(2, TE) + chao(3, CR) + chao(4, SD) + chao(5, DD)
    o += ...
    render(__file__, o, N)

As funções são peças soltas (caixa, círculo, título, ícone). Elas não decidem o layout.
O desenho de cada post é seu.
"""
import glob, math, os, pathlib, re, shutil, subprocess, sys, tempfile

RAIZ = next((p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir()), None)
if RAIZ is None: raise SystemExit('Não achei a pasta marca/. Rode de dentro do repositório claude-artes.')
MARCA = RAIZ / 'marca'
W, H, A = 1080, 1350, 92          # largura e altura do slide, margem lateral
# paleta @kifer.saude, sempre em cor chapada
TE = '#872d13'; RU = '#b04a24'; CL = '#d9774a'; GO = '#e9c27a'; PS = '#f0cfc0'; CO = '#c98a63'
SD = '#e6d2ba'; CR = '#f2ebe3'; OF = '#fbf6ef'; DD = '#2e1a11'; TX = '#4a2a1e'; EB = '#1f110a'
VERDE_ZAP = '#25a75a'             # só no selo do WhatsApp
X = lambda i: (i - 1) * W         # x inicial do slide i (o primeiro é 1)

# ---------- arquivos da marca
_url = lambda p: pathlib.Path(p).resolve().as_uri()
FF = ''.join(f"@font-face{{font-family:Sora;font-weight:{w};src:url('{_url(MARCA/f'fontes/Sora-{w}.ttf')}')}}" for w in (300, 400, 600, 700, 800))
FF += ''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url('{_url(MARCA/f'fontes/Poppins-{w}.ttf')}')}}" for w in (400, 500, 600))
FF += f"@font-face{{font-family:Hand;src:url('{_url(MARCA/'fontes/HomemadeApple-Regular.ttf')}')}}"
FF += f"@font-face{{font-family:Playfair;font-weight:400 900;src:url('{_url(MARCA/'fontes/PlayfairDisplay-VF.ttf')}')}}@font-face{{font-family:Playfair;font-style:italic;font-weight:400 900;src:url('{_url(MARCA/'fontes/PlayfairDisplay-Italic-VF.ttf')}')}}"
CSS = FF + "*{margin:0;padding:0;box-sizing:border-box}.a{position:absolute}.f{display:flex;align-items:center}b{font-weight:600}body{-webkit-font-smoothing:antialiased}"
_IC = {}
def _icones(peso):
    if peso not in _IC:
        _IC[peso] = dict(l.rstrip('\n').split('\t') for l in open(MARCA / f'icones/phosphor-{peso}.tsv', encoding='utf8'))
    return _IC[peso]
def icones(busca, peso='fill'):
    """nomes de ícones que contêm a busca, em inglês: icones('heart')"""
    return [n for n in _icones(peso) if busca in n]
def _desenho(n, peso):
    d = _icones(peso)
    if n not in d: raise SystemExit(f'Ícone "{n}" não existe. Parecidos: {icones(n.split("-")[0], peso)[:12]}')
    return d[n]
def _limpa(t): return re.sub(r'<\?xml.*?\?>|<title>.*?</title>', '', t, flags=re.S)
_KS = _limpa((MARCA / 'logos/kifer-ks.svg').read_text(encoding='utf8'))
_ZAP = _limpa((MARCA / 'logos/whatsapp.svg').read_text(encoding='utf8')).replace('fill="currentColor"', '')

# ---------- HTML
def box(x, y, html='', st=''): return f'<div class="a" style="left:{x}px;top:{y}px;{st}">{html}</div>'
def chao(i, cor, n=1, st=''): return box(X(i), 0, '', f'width:{W*n}px;height:{H}px;background:{cor};{st}')
def clip(i, html, n=1):
    """prende um desenho aos slides i..i+n-1. As coordenadas de dentro continuam sendo as da faixa inteira"""
    return f'<div class="a" style="left:{X(i)}px;top:0;width:{W*n}px;height:{H}px;overflow:hidden"><div class="a" style="left:{-X(i)}px;top:0;width:20000px;height:{H}px">{html}</div></div>'
def col(i, html, top=203, w=896, left=None): return box(X(i) + (A if left is None else left), top, html, f'width:{w}px')
def pg(i, n, cor): return box(X(i), 94, f'{i:02d} / {n:02d}', f'width:{W-A}px;text-align:right;font:600 23px Sora;letter-spacing:.1em;color:{cor}')
def eb(t, cor): return f'<div style="font:700 25px/1.2 Sora;letter-spacing:.17em;color:{cor}">{t}</div>'
def olho(x, y, t, cor, s=25): return box(x, y, t, f'font:700 {s}px/1.2 Sora;letter-spacing:.17em;color:{cor};white-space:nowrap')
def tit(t, cor, s=100, w=800, lh=1.02, ls='-.062em'): return f'<div style="font:{w} {s}px/{lh} Sora;letter-spacing:{ls};color:{cor}">{t}</div>'
def h(t, cor, s=88, mt=20, w=800): return f'<div style="font:{w} {s}px/1.03 Sora;letter-spacing:-.056em;color:{cor};margin-top:{mt}px">{t}</div>'
def p(t, cor=TX, mt=30, s=38, lh=1.46): return f'<div style="font:400 {s}px/{lh} Poppins;color:{cor};margin-top:{mt}px">{t}</div>'
def nota(t, cor, mt=28, s=24): return f'<div style="font:500 {s}px/1.45 Poppins;color:{cor};margin-top:{mt}px">{t}</div>'
def mao(t, x, y, s, cor, r=-4): return box(x, y, t, f'font:{s}px/1.4 Hand;white-space:nowrap;color:{cor};transform:rotate({r}deg);transform-origin:left')
def plano(html, x, y, graus, st=''):
    """texto deitado em um plano inclinado (dobra de papel, placa, lateral de caixa), acompanhando a borda"""
    return box(x, y, html, f'transform:skewY({graus}deg);transform-origin:left top;{st}')
def ic(n, s, cor, peso='fill'): return f'<svg width="{s}" height="{s}" viewBox="0 0 256 256" style="display:block;flex:none"><path fill="{cor}" d="{_desenho(n, peso)}"/></svg>'
def quad(n, fundo, cor, s=92, r=24, peso='fill'): return f'<div class="f" style="width:{s}px;height:{s}px;border-radius:{r}px;background:{fundo};justify-content:center;flex:none">{ic(n, int(s*.58), cor, peso)}</div>'
def zap(s, cor='#fff'): return re.sub(r'<svg ', f'<svg width="{s}" height="{s}" fill="{cor}" style="display:block;flex:none" ', _ZAP, count=1)
def ks(w, cor): return re.sub(r'<svg ', f'<svg width="{w}" style="display:block;flex:none" ', re.sub(r'fill="#[0-9a-fA-F]{6}"', f'fill="{cor}"', _KS), count=1)
def kslinha(x, y, w, cor, r=0, sw=1.6):
    """logo só em contorno, para textura de fundo. Use grande e cortado"""
    t = re.sub(r'fill="#[0-9a-fA-F]{6}"', f'fill="none" stroke="{cor}" stroke-width="{sw}"', _KS)
    return box(x, y, re.sub(r'<svg ', f'<svg width="{w}" style="display:block;overflow:visible" ', t, count=1), f'transform:rotate({r}deg)')
def zp(fundo=OF, c1=DD, c2=TX, t='Chama a Kifer no WhatsApp', s='pelo link da bio.', mt=46, w=896):
    """cartão de contato do último slide, com o logo oficial do WhatsApp"""
    return f'<div class="f" style="margin-top:{mt}px;width:{w}px;background:{fundo};border-radius:28px;padding:30px 34px;gap:28px"><div class="f" style="width:98px;height:98px;border-radius:50%;background:{VERDE_ZAP};justify-content:center;flex:none">{zap(58)}</div><div style="font:600 33px/1.4 Poppins;color:{c1}">{t}<br><span style="font-weight:400;color:{c2}">{s}</span></div></div>'
def lock(x, y, cor, cor_texto, s=54): return box(x, y, f'{ks(s, cor)}<span style="font:600 {int(s*.61)}px Sora;letter-spacing:-.03em;color:{cor_texto}">Kifer Saúde</span>', 'display:flex;align-items:center;gap:16px;white-space:nowrap')
def foto(x, y, w, h_, src, iw, ix=0, iy=0, over='', st=''):
    """foto recortada. iw, ix e iy são largura e posição da imagem dentro da janela. Sem o arquivo, mostra um bloco liso com aviso"""
    if src and os.path.exists(src): dentro = f'<img class="a" src="{_url(src)}" style="left:{ix}px;top:{iy}px;width:{iw}px">'
    else:
        print('AVISO: foto ausente, ficou um bloco liso no lugar:', src); dentro = f'<div class="a" style="left:0;top:0;width:100%;height:100%;background:{CO}"></div>'
    if over: dentro += f'<div class="a" style="left:0;top:0;width:100%;height:100%;background:{over}"></div>'
    return box(x, y, dentro, f'width:{w}px;height:{h_}px;overflow:hidden;{st}')
def img(x, y, w, src, st=''): return f'<img class="a" src="{_url(src)}" style="left:{x}px;top:{y}px;width:{w}px;{st}">'
PONTO = lambda cor, s=46: f'background-image:radial-gradient({cor} 2.6px,transparent 3px);background-size:{s}px {s}px;'   # pontilhado discreto, no st do chao

# ---------- SVG, na coordenada da faixa inteira
def g_(corpo, st=''): return f'<svg class="a" style="left:0;top:0;overflow:visible;{st}" width="10" height="10">{corpo}</svg>'
def ci(x, y, r, c, ex=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {ex}/>'
def rt(x, y, w, h_, r, c, ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h_}" rx="{r}" fill="{c}" {ex}/>'
def poli(P, c, ex=''): return '<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + f'Z" fill="{c}" {ex}/>'
def pa(d, c, ex=''): return f'<path d="{d}" fill="{c}" {ex}/>'
def tr(d, c, w, ex=''): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {ex}/>'
def tx(x, y, t, s, c, w=800, a='middle', ls='-.05em', ex=''): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Sora" font-weight="{w}" font-size="{s}" letter-spacing="{float(ls[:-2])*s if ls.endswith("em") else ls}" fill="{c}" {ex}>{t}</text>'
def gt(corpo, transform): return f'<g transform="{transform}">{corpo}</g>'
def icg(n, x, y, s, c, r=0, peso='fill'):
    """ícone dentro do SVG, com o centro em x, y"""
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s/256}) translate(-128 -128)"><path fill="{c}" d="{_desenho(n, peso)}"/></g>'

# ---------- motores que fotografam o HTML
def _achar_chrome():
    c = [os.environ.get('KIFER_CHROME')] + [shutil.which(n) for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge', 'microsoft-edge')]
    c += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge']
    for b in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        if os.environ.get(b): c += [os.path.join(os.environ[b], 'Google/Chrome/Application/chrome.exe'), os.path.join(os.environ[b], 'Microsoft/Edge/Application/msedge.exe')]
    c += sorted(glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium*/chrome-linux*/*hrome*')))
    return next((x for x in c if x and os.path.isfile(x) and os.access(x, os.X_OK)), None)
def _playwright(hp, out, w, h_):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        exe = _achar_chrome()
        try: b = pw.chromium.launch(args=['--allow-file-access-from-files'])
        except Exception:
            if not exe: raise
            b = pw.chromium.launch(executable_path=exe, args=['--allow-file-access-from-files', '--no-sandbox'])
        pag = b.new_page(viewport={'width': w, 'height': h_}); pag.goto(_url(hp)); pag.evaluate('document.fonts.ready'); pag.wait_for_timeout(400)
        pag.screenshot(path=out); b.close()
def _chrome(hp, out, w, h_):
    exe = _achar_chrome()
    if not exe: raise RuntimeError('nenhum Chrome, Chromium ou Edge encontrado')
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run([exe, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--force-device-scale-factor=1', f'--user-data-dir={t}', f'--window-size={w},{h_+200}', '--virtual-time-budget=4000', f'--screenshot={out}', _url(hp)], capture_output=True, timeout=120)
    if not os.path.exists(out): raise RuntimeError(r.stderr.decode(errors='ignore')[-300:])
def _webkit(hp, out, w, h_):
    if not shutil.which('xvfb-run'): raise RuntimeError('sem xvfb-run')
    py = next((e for e in [os.environ.get('KIFER_PYTHON_GI'), '/usr/bin/python3', *sorted(glob.glob('/usr/bin/python3.1?'))] if e and os.path.exists(e) and subprocess.run([e, '-c', 'import gi'], capture_output=True).returncode == 0), None)
    if not py: raise RuntimeError('nenhum Python com o módulo gi')
    r = subprocess.run(['xvfb-run', '-a', '-s', f'-screen 0 {w+20}x{h_+50}x24', py, str(pathlib.Path(__file__).with_name('render_webkit.py')), hp, out, str(w), str(h_)], capture_output=True, timeout=120)
    if not os.path.exists(out): raise RuntimeError(r.stderr.decode(errors='ignore')[-300:])
def _weasy(hp, out, w, h_):
    import weasyprint
    try: import pymupdf as fitz
    except ImportError: import fitz
    t = open(hp, encoding='utf8').read().replace('<style>', f'<style>@page{{size:{w}px {h_}px;margin:0}}', 1)
    d = fitz.open(stream=weasyprint.HTML(string=t, base_url=os.path.dirname(hp)).write_pdf(), filetype='pdf')
    d[0].get_pixmap(matrix=fitz.Matrix(w / d[0].rect.width, h_ / d[0].rect.height)).save(out)
MOTORES = {'playwright': _playwright, 'chrome': _chrome, 'webkit': _webkit, 'weasyprint': _weasy}
def fotografar(html, w, h_=H, css='', motor=None):
    """HTML -> imagem PIL de w x h_. Tenta os motores na ordem. Force um com KIFER_MOTOR=chrome"""
    from PIL import Image
    motor = motor or os.environ.get('KIFER_MOTOR'); erros = []
    with tempfile.TemporaryDirectory() as t:
        hp, out = f'{t}/faixa.html', f'{t}/faixa.png'
        open(hp, 'w', encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{CSS}{css}html,body{{width:{w}px;height:{h_}px;overflow:hidden}}body{{position:relative}}</style><body><div style="position:absolute;left:0;top:0;width:{w}px;height:{h_}px;overflow:hidden">{html}</div>')
        for nome in ([motor] if motor else MOTORES):
            try:
                MOTORES[nome](hp, out, w, h_)
                im = Image.open(out).convert('RGB').crop((0, 0, w, h_)); im.load(); print('motor:', nome); return im
            except Exception as e: erros.append(f'  {nome}: {str(e).splitlines()[0][:140] if str(e) else type(e).__name__}')
    raise SystemExit('Nenhum motor fotografou o HTML.\n' + '\n'.join(erros) + '\nVeja references/pipeline.md. Sem navegador, use scripts/faixa_pillow.py.')
def render(script, html, n, css='', nome='{:02d}.jpg', saida=None):
    """grava 01.jpg... na pasta do tema (a de cima de fonte/) e a conferência em fonte/_conferir/"""
    from conferir import folha
    aqui = pathlib.Path(script).resolve().parent
    out = pathlib.Path(saida) if saida else (aqui.parent if aqui.name == 'fonte' else aqui / 'saida' / pathlib.Path(script).stem)
    out.mkdir(parents=True, exist_ok=True)
    if '—' in html or '–' in html: print('AVISO: há travessão no texto. A marca não usa.')
    im = fotografar(html, n * W, H, css); arq = []
    for i in range(n):
        f = out / nome.format(i + 1); im.crop((i * W, 0, (i + 1) * W, H)).save(f, quality=93, subsampling=0); arq.append(str(f))
    folha(arq); print('pronto:', out)
    return out
