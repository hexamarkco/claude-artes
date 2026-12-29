"""Diz o que dá para fazer neste ambiente. python checar_ambiente.py"""
import importlib.util as u, os, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
raiz = next((p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir()), None)
tem = lambda m: u.find_spec(m) is not None
print('Python', sys.version.split()[0]); print('marca/ encontrada' if raiz else 'FALTA a pasta marca/, baixe o repositório')
if raiz: print('fontes:', len(list((raiz / 'marca/fontes').glob('*.ttf'))), 'de 11')
for m, para in (('PIL', 'obrigatório para tudo (pip install pillow)'), ('playwright', 'motor recomendado'), ('weasyprint', 'motor reserva, com pymupdf'), ('fontTools', 'ícones no plano sem navegador'), ('numpy', 'vídeos e meio-tom'), ('scipy', 'som dos vídeos'), ('skia', 'vídeos (pip install skia-python)'), ('uharfbuzz', 'texto dos vídeos')):
    print(f'{"ok    " if tem(m) else "falta "} {m:11s} {para}')
print('ok    ' if shutil.which('ffmpeg') else 'falta ', 'ffmpeg      vídeos')
if tem('PIL') and raiz:
    import kit
    try: nav = kit._achar_chrome()
    except Exception: nav = None
    print('navegador:', nav or 'nenhum encontrado fora do Playwright')
    try: kit.fotografar('<div style="width:200px;height:200px;background:#872d13"></div>', 200, 200); print('=> dá para usar kit.py (qualidade final)')
    except SystemExit as e: print(e); print('=> use faixa_pillow.py, plano reserva')
