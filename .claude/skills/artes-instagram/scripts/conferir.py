"""Folhas de conferência de um carrossel. Só usa Pillow.

    python conferir.py kifer.saude/2027-04/meu-tema     (ou vários .jpg)

Gera em <pasta>/fonte/_conferir/ (ou <pasta>/_conferir/):
  tira-1.jpg...  três slides colados, para ver a integração
  cortes.jpg     cada linha de corte ampliada, para achar texto cortado ou forma que não continua
  grade.jpg      a capa como aparece na grade do perfil (3:4) e em miniatura
E avisa medidas erradas, slides faltando e arquivos pesados.
"""
import os, pathlib, sys
from PIL import Image, ImageDraw
W, H = 1080, 1350
def folha(arqs):
    arqs = [pathlib.Path(a) for a in arqs]; base = arqs[0].parent
    out = (base / 'fonte' if (base / 'fonte').is_dir() else base) / '_conferir'; out.mkdir(parents=True, exist_ok=True)
    for v in out.glob('tira-*.jpg'): v.unlink()
    ims = []
    for a in arqs:
        im = Image.open(a).convert('RGB'); ims.append(im); mb = os.path.getsize(a) / 1e6
        if im.size != (W, H): print(f'AVISO: {a.name} tem {im.size}, o padrão é 1080 x 1350')
        if mb > 8: print(f'AVISO: {a.name} tem {mb:.1f} MB')
    n = len(ims); F = Image.new('RGB', (n * W, H))
    for i, im in enumerate(ims): F.paste(im.resize((W, H)) if im.size != (W, H) else im, (i * W, 0))
    for j in range(0, n, 3):
        c = F.crop((j * W, 0, min(n, j + 3) * W, H)); c.resize((int(c.width * .6), 810), Image.LANCZOS).save(out / f'tira-{j//3+1}.jpg', quality=88)
    if n > 1:
        S = Image.new('RGB', ((n - 1) * 380, 1130), '#888')
        for k in range(1, n):
            t = F.crop((k * W - 220, 0, k * W + 220, H)).resize((368, 1129), Image.LANCZOS)
            d = ImageDraw.Draw(t)
            for y in range(0, 1129, 24): d.line((184, y, 184, y + 6), fill='#00c8ff')
            S.paste(t, ((k - 1) * 380 + 6, 0))
        S.save(out / 'cortes.jpg', quality=90)
    c = ims[0].resize((W, H)); g = c.crop(((W - 1012) // 2, 0, (W + 1012) // 2, H))
    S = Image.new('RGB', (1180, 720), '#ffffff'); S.paste(g.resize((525, 700), Image.LANCZOS), (10, 10)); S.paste(g.resize((180, 240), Image.LANCZOS), (560, 10)); S.save(out / 'grade.jpg', quality=90)
    print('conferência em', out); return out
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    if len(a) == 1 and os.path.isdir(a[0]): a = sorted(str(f) for f in pathlib.Path(a[0]).glob('[0-9][0-9].jpg'))
    if not a: raise SystemExit('Nenhum 01.jpg, 02.jpg... nessa pasta.')
    folha(a)
