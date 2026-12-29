"""Base das artes de status (1080 x 1920). Usa as peças do kit dos carrosséis e só troca o tamanho da folha.

Cada arte tem o seu desenho. Aqui ficam só o que se repete: folha, símbolo do Instagram e exportação.
Área livre para texto: de 250 a 1600 px de altura. O WhatsApp cobre o resto com o nome, a legenda e a resposta.
"""
import pathlib, sys
RAIZ = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
sys.path.insert(0, str(RAIZ / '.claude/skills/artes-instagram/scripts'))
from kit import *
AT = 1920
DESTINO = pathlib.Path(__file__).resolve().parent.parent

def folha(cor, st=''): return box(0, 0, '', f'width:{W}px;height:{AT}px;background:{cor};{st}')

def ig(s, cor, fundo=None):
    """símbolo do Instagram em cor chapada, solto ou dentro de um círculo. Nunca em quadrado"""
    base = f'<circle cx="50" cy="50" r="50" fill="{fundo}"/>' if fundo else ''
    k = .56 if fundo else 1
    return f'''<svg width="{s}" height="{s}" viewBox="0 0 100 100" style="display:block;flex:none">{base}<g transform="translate({50-50*k} {50-50*k}) scale({k})"><rect x="6" y="6" width="88" height="88" rx="26" fill="none" stroke="{cor}" stroke-width="9"/><circle cx="50" cy="50" r="21" fill="none" stroke="{cor}" stroke-width="9"/><circle cx="74" cy="26" r="6" fill="{cor}"/></g></svg>'''

def arroba(x, y, s, cor, cor_ig=None, st=''):
    """símbolo + @kifer.saude"""
    return box(x, y, f'{ig(int(s*1.02), cor_ig or cor)}<span style="font:800 {s}px/1 Sora;letter-spacing:-.045em;color:{cor};position:relative;top:-{s*.04:.0f}px">@kifer.saude</span>', f'display:flex;align-items:center;gap:{s*.32:.0f}px;white-space:nowrap;{st}')

def salvar(html, nome):
    im = fotografar(html, W, AT)
    im.convert('RGB').save(DESTINO / f'{nome}.png', optimize=True)
    print(nome, im.size)
