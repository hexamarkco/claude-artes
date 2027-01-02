"""Junta a base pronta deste exemplo com as imagens geradas. Só precisa de Pillow, sem navegador e sem internet.

    python montar.py <pasta> capas      as três capas lado a lado, para mostrar e parar
    python montar.py <pasta>            01.jpg em diante e a tira, depois da escolha
    python montar.py <pasta> --saida <pasta>

A pasta tem montagem.json (posições, na coordenada da faixa inteira), base.png (fundo, desenho e texto
já no lugar) e imagens/. Para mover ou aumentar uma imagem, mude os números do montagem.json.
Imagem que ainda não existe aparece como bloco riscado, e o programa avisa. Arte com bloco riscado não está pronta.
"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1350
faltou = []
def abrir(f):
    im = Image.open(f).convert('RGBA'); sobra = im.getchannel('A').point(lambda v: 255 if v > 12 else 0).getbbox()
    if im.getchannel('A').getextrema()[0] > 250: print(f'AVISO: {f.name} veio sem fundo transparente. Gere de novo pedindo transparência.')
    return im.crop(sobra) if sobra else im
def vazio(w, h, rotulo):
    im = Image.new('RGBA', (w, h), (251, 246, 239, 150)); d = ImageDraw.Draw(im)
    for x in range(-h, w, 34): d.line((x, h, x+h, 0), fill=(46, 26, 17, 70), width=12)
    d.rectangle((0, 0, w-1, h-1), outline=(46, 26, 17, 255), width=5)
    fonte = next((p/'marca/fontes/Sora-800.ttf' for p in pathlib.Path(__file__).resolve().parents if (p/'marca').is_dir()), None)
    d.text((w/2, h/2), rotulo, font=ImageFont.truetype(str(fonte), 40) if fonte else None, fill=(46, 26, 17, 255), anchor='mm'); return im
def colar(tela, pasta, fig):
    """encaixa a imagem na caixa x, y, w, h sem deformar. ancora diz em que lado ela encosta"""
    x, y, w, h = (fig[k] for k in 'xywh'); f = pasta/'imagens'/fig['arquivo']; ax, ay = fig.get('ancora', [.5, .5])
    if f.exists():
        im = abrir(f); e = min(w/im.width, h/im.height); im = im.resize((round(im.width*e), round(im.height*e)), Image.LANCZOS)
    else: faltou.append(fig['arquivo']); im = vazio(w, h, fig['nome'])
    cx, cy = x + (w-im.width)*ax + im.width/2, y + (h-im.height)*ay + im.height/2
    if fig.get('giro'): im = im.rotate(-fig['giro'], expand=True, resample=Image.BICUBIC)
    tela.alpha_composite(im, (max(0, round(cx-im.width/2)), max(0, round(cy-im.height/2))))
def faixa(pasta, m, so_capa=False):
    tela = Image.open(pasta/m['base']).convert('RGBA')
    for fig in m['figuras']:
        if not so_capa or fig['x'] < W:
            colar(tela, pasta, fig)
    return tela.convert('RGB')
def cheia(pasta, c):
    """capa de foto em tela cheia, cortada no centro, com a camada de texto por cima"""
    f = pasta/'imagens'/c['arquivo']
    if f.exists():
        im = Image.open(f).convert('RGBA'); e = max(W/im.width, H/im.height); im = im.resize((round(im.width*e), round(im.height*e)), Image.LANCZOS)
        l, t = (im.width-W)//2, round((im.height-H)*c.get('corte', .5)); im = im.crop((l, t, l+W, t+H))
    else: faltou.append(c['arquivo']); im = Image.open(pasta/c['esboco']).convert('RGBA')
    im.alpha_composite(Image.open(pasta/c['texto']).convert('RGBA')); return im.convert('RGB')
def main():
    a = sys.argv[1:]
    if not a: raise SystemExit(__doc__)
    pasta = pathlib.Path(a[0]).resolve(); m = json.load(open(pasta/'montagem.json', encoding='utf8'))
    saida = pathlib.Path(a[a.index('--saida')+1]) if '--saida' in a else pasta/'saida'; saida.mkdir(parents=True, exist_ok=True)
    if 'capas' in a:
        ims = [faixa(pasta, m, so_capa=True).crop((0, 0, W, H)) if c.get('lamina') else cheia(pasta, c) for c in m['capas']]
        folha = Image.new('RGB', (len(ims)*(W+40)+40, H+80), '#fbf6ef')
        for i, (c, im) in enumerate(zip(m['capas'], ims)): im.save(saida/f"capa-{c['nome']}.jpg", quality=92); folha.paste(im, (40+i*(W+40), 40))
        folha.resize((folha.width//2, folha.height//2), Image.LANCZOS).save(saida/'tres-capas.jpg', quality=90)
    else:
        tela = faixa(pasta, m); n = tela.width//W
        for i in range(n): tela.crop((i*W, 0, (i+1)*W, H)).save(saida/f'{i+1:02d}.jpg', quality=93, subsampling=0)
        tela.resize((n*432, 540), Image.LANCZOS).save(saida/'tira.jpg', quality=90)
    if faltou: print('ESBOÇO, não é arte pronta. Faltam em imagens/:', ', '.join(dict.fromkeys(faltou)))
    print('pronto:', saida)
if __name__ == '__main__': main()
