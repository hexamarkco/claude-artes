"""Gera kit-para-chat.zip, para anexar em um chat que roda Python mas não enxerga os arquivos do repositório.

    python .claude/skills/artes-instagram/scripts/empacotar_kit.py

Leva só Pillow (e fontTools para ícones e logos). Rode de novo quando mudar CRIAR.md, gestos.py ou faixa_pillow.py.
"""
import pathlib, zipfile
SK = pathlib.Path(__file__).resolve().parents[1]; RAIZ = next(p for p in SK.parents if (p/'marca').is_dir())
L = [(SK/'CRIAR.md', 'CRIAR.md')] + [(SK/'scripts'/n, f'scripts/{n}') for n in ('faixa_pillow.py', 'gestos.py', 'conferir.py')]
L += [(SK/'references'/n, f'references/{n}') for n in ('composicoes.jpg', 'aprovadas.jpg', 'antes-e-depois.jpg', 'acabamento.jpg', 'como-pensamos.md', 'texto-e-fatos.md')]
L += [(p, str(p.relative_to(RAIZ))) for d in ('fontes', 'icones', 'logos') for p in sorted((RAIZ/'marca'/d).iterdir()) if 'Playfair' not in p.name and p.suffix != '.png']
L += [(RAIZ/'kifer.saude/2027-03/preventivo-mudou/06.jpg', 'referencia-ultimo-slide.jpg')]
LEIA = '''Kit das artes do @kifer.saude para usar dentro de um chat com Python.
1. Descompacte tudo em uma pasta e leia CRIAR.md. Este é o caso B.
2. No código: import sys; sys.path.insert(0, 'scripts'); from gestos import *
3. Os links de CRIAR.md que saem desta pasta apontam para o repositório hexamarkco/claude-artes.
'''
with zipfile.ZipFile(SK/'kit-para-chat.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for o, d in [('leia', 'LEIA.txt')] + L:
        i = zipfile.ZipInfo(d, (2027, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16
        z.writestr(i, LEIA if o == 'leia' else o.read_bytes())
print('pronto:', SK/'kit-para-chat.zip', round((SK/'kit-para-chat.zip').stat().st_size/1e6, 1), 'MB')
