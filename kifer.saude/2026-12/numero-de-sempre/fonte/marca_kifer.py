"""Junta fontes, logos e ícones da pasta marca/ em uma pasta de trabalho, para os códigos desta arte."""
import os, pathlib, shutil
RAIZ = next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'marca').is_dir())
B = os.environ.get('KIFER_BUILD', '/tmp/kifer-build'); A = B + '/marca'; AQUI = str(pathlib.Path(__file__).resolve().parent)
os.makedirs(A, exist_ok=True)
for d in ('fontes', 'logos'):
    for f in (RAIZ / 'marca' / d).iterdir(): shutil.copy(f, A)
HAND = A + '/HomemadeApple-Regular.ttf'; shutil.copy(HAND, B)
def icones(peso, nomes, sufixo=''):
    """Grava em B os ícones Phosphor pedidos, como svg."""
    t = dict(l.rstrip('\n').split('\t', 1) for l in open(RAIZ / f'marca/icones/phosphor-{peso}.tsv'))
    for n in nomes:
        d = t[n]; d = d if d.lstrip().startswith('<') else f'<path d="{d}"/>'
        open(f'{B}/{n}{sufixo}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor">{d}</svg>')
