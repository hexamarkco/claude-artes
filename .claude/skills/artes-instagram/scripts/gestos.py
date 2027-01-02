"""Gestos de composição: escala, sangria e continuidade já resolvidas, só com Pillow.

Não são modelos de post. Cada gesto é um verbo que o desenho faz ao longo dos slides (esticar, encher, medir,
acumular, aproximar, abrir, virar letra, desenrolar). Escolha o verbo da SUA ideia e troque o objeto, as cores,
o tamanho e o lugar. Dá para misturar dois. Se a ideia pede outro, desenhe com a Faixa direto.

    import sys; sys.path.insert(0, '<pasta scripts>')
    from gestos import *
    f = Faixa(6, [GO, CR, CL, SD, DD, TE])
    fita(f, 'M0 1170 L1750 1170 C2050 1170 2160 1060 2160 800', [(200, TE), (150, OF)])   # cruza os cortes sozinha
    figura(f, 'pessoa.png', 20, 420, 1200, 860)        # PNG transparente. Sem o arquivo, bloco riscado
    f.texto(X(2)+A, 190, 'Título', 118, DD)
    fechamento(f, 'Título final<br>em duas linhas', 'Apoio em uma ou duas linhas.', 'Chamada do cartão')
    f.salvar('kifer.saude/2027-07/meu-tema')

Veja todos desenhados:  python gestos.py <pasta>      (gera composicoes.jpg)
A coordenada é sempre a da faixa inteira. X(2) é onde começa o slide 2.
"""
import math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from faixa_pillow import *
FALTAM = []

# ---------- base
def pontos(d, passos=40):
    """'M x y L x y C x y x y x y' em maiúsculas vira lista de pontos"""
    n = [float(v) if v[-1].isdigit() else v for v in re.findall(r'[MLC]|-?\d+(?:\.\d+)?', d)]; P = []; i = 0; op = 'M'
    while i < len(n):
        if isinstance(n[i], str): op = n[i]; i += 1
        if op in 'ML': P.append((n[i], n[i+1])); i += 2
        else:
            (x0, y0), c = P[-1], n[i:i+6]; i += 6
            for k in range(1, passos+1):
                t = k/passos; u = 1-t
                P.append(tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c_ + t**3*e for a, b, c_, e in ((x0, c[0], c[2], c[4]), (y0, c[1], c[3], c[5]))))
    return P
def borda(P, e):
    """contorno de um traço grosso com ponta reta"""
    L, R = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i-1)], P[min(len(P)-1, i+1)]; dx, dy = b[0]-a[0], b[1]-a[1]; m = math.hypot(dx, dy) or 1
        L.append((x-dy/m*e/2, y+dx/m*e/2)); R.append((x+dy/m*e/2, y-dx/m*e/2))
    return L + R[::-1]
def copia(f): g = Faixa.__new__(Faixa); g.n = f.n; g.im = f.im.copy(); return g
def janela(f, forma, desenha):
    """desenha uma cena só dentro de uma forma. forma(m) pinta em m, uma Faixa preta, com branco"""
    g = copia(f); desenha(g); m = Faixa(f.n, ['#000']*f.n); forma(m); f.im.paste(g.im, (0, 0), m.im.convert('L'))
def girado(f, cx, cy, w, h, graus, desenha):
    """monta um pedaço reto (placa, etiqueta, cartão) e cola girado, com o centro em cx, cy. desenha(g) usa 0 a w, 0 a h"""
    g = Faixa.__new__(Faixa); g.n = 1 + int(w)//W; k = Image.new('RGB', (g.n*W, H)); g.im = k; desenha(g)
    m = Faixa.__new__(Faixa); m.n = g.n; m.im = Image.new('RGB', k.size); m.ret(0, 0, w, h, '#fff', 26)
    a = k.crop((0, 0, int(w), int(h))).convert('RGBA'); a.putalpha(m.im.crop((0, 0, int(w), int(h))).convert('L'))
    b = Image.new('RGBA', (a.width+12, a.height+12)); b.paste(a, (6, 6)); a = b   # folga, para a borda girada sair lisa
    a = a.rotate(graus, expand=True, resample=Image.BICUBIC); f.im.paste(a, (round(cx-a.width/2), round(cy-a.height/2)), a)
def placa(f, cx, cy, t, tam, cor, fundo, graus=0, peso=700, folga=.55):
    """texto que mora em uma etiqueta, no tamanho dele"""
    w = f.largura(t, tam, peso) + tam*folga*2; h = tam*1.75
    girado(f, cx, cy, w, h, graus, lambda g: (g.ret(0, 0, w, h, fundo), g.texto(w/2, h/2-tam*.5, t, tam, cor, peso, al='c', lh=1)))
def figura(f, arquivo, x, y, w, h, ancora=(.5, 1), graus=0, so=None):
    """encaixa um PNG transparente inteiro na caixa, sem deformar. ancora (.5, 1) encosta no centro de baixo"""
    p = pathlib.Path(arquivo)
    if p.exists():
        im = Image.open(p).convert('RGBA'); al = im.getchannel('A')
        if al.getextrema()[0] > 250: print(f'AVISO: {p.name} não tem fundo transparente. Gere de novo pedindo transparência.')
        im = im.crop(al.point(lambda v: 255 if v > 12 else 0).getbbox()); k = min(w/im.width, h/im.height); im = im.resize((round(im.width*k), round(im.height*k)), Image.LANCZOS)
    else:
        FALTAM.append(p.name); im = Image.new('RGBA', (int(w), int(h)), (251, 246, 239, 120)); d = ImageDraw.Draw(im)
        for a in range(-int(h), int(w), 36): d.line((a, h, a+h, 0), fill=(46, 26, 17, 60), width=12)
        d.rectangle((0, 0, w-1, h-1), outline=DD, width=5); d.text((w/2, h/2), p.stem, font=fonte('sora', 700, 34), fill=DD, anchor='mm')
    if graus: im = im.rotate(graus, expand=True, resample=Image.BICUBIC)
    a, b = round(x+(w-im.width)*ancora[0]), round(y+(h-im.height)*ancora[1])
    if so: e, r = max(0, X(so)-a), min(im.width, X(so)+W-a); im = im.crop((e, 0, r, im.height)); a += e
    f.im.paste(im, (a, b), im)
def fechamento(f, titulo, apoio, chamada, olho='', sub='Chama a Kifer, link na bio.'):
    """último slide padrão do @kifer.saude. Mude só os textos"""
    i = f.n; f.ret(X(i), 0, W, H, TE); f.ret(X(i)+520, -260, 900, 900, '#923c23', 150, so=i); f.pagina(i, GO)
    if olho: f.texto(X(i)+A, 204, olho.upper(), 25, GO, 700, ls=.17)
    y = f.texto(X(i)+A, 250, titulo, 112, OF, lh=1.05, ls=-.045); y = f.paragrafo(X(i)+A, y+34, apoio, 860, 40, '#f3dcc0', lh=1.45)
    f.contato(X(i)+A, y+46, chamada, sub); f.assinatura(X(i)+A, 1212, GO, OF)

# ---------- gestos
def fita(f, d, camadas, so=None):
    """ESTICAR. Um traço grosso que atravessa slides e abre ninhos para o texto. camadas = [(largura, cor), ...] de fora para dentro.
    Vira perna, língua, cachecol, estrada, mangueira, rabo, fio de telefone"""
    P = pontos(d) if isinstance(d, str) else d
    for e, c in camadas: f.poligono(borda(P, e), c, so)
def nivel(f, i, y, cor, onda=26, n=1, fase=0):
    """ENCHER. Um líquido que sobe ou baixa de slide em slide. Use o mesmo y dos dois lados do corte ou suba em rampa com y=(y1, y2)"""
    a, b = y if isinstance(y, tuple) else (y, y); L = n*W
    f.poligono([(X(i)+x, a+(b-a)*(x/L)**2*(3-2*x/L)+onda*math.sin((X(i)+x)/W*math.tau*1.5+fase)) for x in range(0, L+1, 12)] + [(X(i)+L, H), (X(i), H)], cor)
def medidor(f, cx, cy, r, v, cores, ponteiro=DD, so=None):
    """MEDIR. Um instrumento gigante, preso ao mesmo lugar, que muda de valor a cada slide. v de 0 a 1"""
    n = len(cores); p = lambda g, q: (cx-q*math.cos(g*math.pi), cy-q*math.sin(g*math.pi))
    for k, c in enumerate(cores): f.poligono([p((k+j/20)/n, r) for j in range(21)] + [p((k+1-j/20)/n, r*.62) for j in range(21)], c, so)
    f.poligono([p(v, r*.93), p(v+.5, r*.05), p(v-.5, r*.05)], ponteiro, so); f.circulo(cx, cy, r*.2, ponteiro, so)
def pilha(f, desenha, lugares):
    """ACUMULAR. A mesma peça entra mais uma vez a cada slide. lugares = [(slide, [(cx, cy, tamanho), ...]), ...]"""
    for i, L in lugares:
        for k, (x, y, s) in enumerate(L): desenha(f, X(i)+x, y, s, k, i)
def letra_janela(f, t, x, y, tam, desenha, al='l', ls=-.06):
    """VIRAR LETRA. Número ou palavra gigante que é uma janela para a cena, para a lista ou para a foto"""
    janela(f, lambda m: m.texto(x, y, t, tam, '#fff', 800, al=al, ls=ls, lh=1), desenha)
def papel(f, x, y, w, h, cor=OF, dente=27, lado='baixo'):
    """DESENROLAR. Papel com borda picotada, que entra por um lado e segue para o próximo slide. Recibo, exame, fila, rolo"""
    if lado == 'baixo': n = max(2, round(w/dente)); q = w/n; f.poligono([(x, y), (x+w, y)] + [(x+w-k*q/2, y+h-(dente*.7 if k % 2 else 0)) for k in range(2*n+1)], cor)
    else: n = max(2, round(h/dente)); q = h/n; f.poligono([(x, y)] + [(x+w-(dente*.7 if k % 2 else 0), y+k*q/2) for k in range(2*n+1)] + [(x, y+h)], cor)
def invade(f, i, cor, quanto=220, lado='d', barriga=.5):
    """a cor do slide i avança em curva para dentro do vizinho. Troca o corte seco por uma barriga"""
    x = X(i)+W if lado == 'd' else X(i); s = 1 if lado == 'd' else -1
    f.poligono([(x-s, 0)] + [(x+s*quanto*math.sin(math.pi*min(1, max(0, k/40)))**(1/max(.2, barriga*2)), H*k/40) for k in range(41)] + [(x-s, H)], cor)

# ---------- catálogo: oito gestos, três slides cada, com objetos bobos de propósito
def _dem():
    def t(f, i, x, y, a, cor, s=104): return f.texto(X(i)+x, y, a, s, cor, lh=1)
    def estica():
        f = Faixa(3, [GO, CR, CL]); fita(f, 'M-40 1120 L700 1120 C1000 1120 1080 980 1080 760 L1080 640 C1080 420 1240 300 1620 300 C2000 300 2160 420 2160 640 L2160 800 C2160 1020 2340 1120 2620 1120 L3300 1120', [(210, TE), (150, OF), (90, TE), (30, OF)])
        t(f, 1, A, 110, 'Estica', TE, 190); t(f, 2, 150, 560, 'O texto mora<br>na curva', DD, 88); t(f, 3, 220, 180, 'E segue<br>de outro<br>jeito', DD); return f
    def enche():
        f = Faixa(3, [CR, CR, CR]); nivel(f, 1, (1130, 860), RU); nivel(f, 2, (860, 470), RU); nivel(f, 3, (470, 120), RU)
        t(f, 1, A, 130, 'Enche', TE, 190); t(f, 2, A, 130, 'Sobe', DD, 130); t(f, 3, A, 600, 'Até cobrir<br>o título', OF, 130); return f
    def mede():
        f = Faixa(3, [TE, CR, GO]); C = [OF, PS, GO, CL, RU]
        for i, v, c in ((1, .15, EB), (2, .55, DD), (3, .96, DD)): medidor(f, X(i)+540, 1360, 640, v, C if i != 3 else [OF, PS, CO, CL, TE], c, i)
        t(f, 1, A, 130, 'Mede', OF, 210); t(f, 2, A, 130, 'O objeto fica', DD, 120); t(f, 3, A, 130, 'O valor muda', TE, 120); return f
    def acumula():
        f = Faixa(3, [SD, SD, SD]); cs = [TE, CL, DD, RU, GO]
        P = [(200, 1240, 250), (470, 1250, 250), (760, 1230, 280), (1000, 1250, 220), (330, 1040, 250), (610, 1020, 270), (880, 1010, 250), (180, 860, 230), (460, 820, 260), (760, 790, 260), (1010, 800, 220), (300, 620, 230), (600, 590, 250), (880, 560, 220)]
        pilha(f, lambda f, x, y, s, k, i: (f.ret(x-s/2, y-s/4, s, s/2, cs[k % 5], s/4, so=i), f.ret(x, y-s/4, s/2, s/2, OF, s/4, so=i)), [(1, P[:2]), (2, P[:7]), (3, P)])
        t(f, 1, A, 130, 'Acumula', TE, 180); t(f, 2, A, 130, 'Mais um,<br>e mais um', DD); t(f, 3, A, 130, 'Opa.', TE, 210); return f
    def aproxima():
        f = Faixa(3, [CL, CL, DD])
        def olho_(x, y, r, so): f.circulo(x, y, r, OF, so); f.circulo(x, y, r*.62, RU, so); f.circulo(x, y, r*.34, EB, so); f.circulo(x+r*.2, y-r*.22, r*.1, OF, so)
        olho_(X(1)+780, 1010, 130, 1); olho_(X(2)+620, 950, 430, 2); olho_(X(3)+700, 1000, 1150, 3)
        t(f, 1, A, 130, 'Aproxima', DD, 172); t(f, 2, A, 130, 'Mais perto', DD, 130); t(f, 3, 470, 830, 'Achou?', OF, 128); return f
    def abre():
        f = Faixa(3, [DD, DD, PS]); f.ret(X(1)+250, 420, 1380, 940, GO, 0); f.ret(X(1)+250, 420, 420, 940, CL); f.poligono([(X(1)+670, 420), (X(1)+1130, 520), (X(1)+1130, 1370), (X(1)+670, 1370)], RU); f.circulo(X(1)+1050, 960, 30, GO)
        f.poligono([(X(2)+550, 1350), (X(2)+550, 420), (X(3), 1180), (X(3), 1350)], '#4a2a1e')
        t(f, 1, A, 130, 'Abre', GO, 230); t(f, 2, 120, 620, 'O que<br>tem<br>dentro', DD, 100); t(f, 3, A, 130, 'A luz da porta<br>chega aqui', DD, 116); f.poligono([(X(3), 1180), (X(3)+700, 1350), (X(3), 1350)], CO); return f
    def letra():
        f = Faixa(3, [TE, TE, CR]); pal = 'consulta exame terapia vacina retorno parto raio x urgência '
        def d(g):
            g.ret(0, 0, 2*W, H, GO)
            for k in range(20): g.texto(-60-(k % 3)*130, 250+k*54, (pal*6)[k*7:], 44, TE, 700)
        letra_janela(f, '48', -30, 290, 1240, d); t(f, 1, A, 90, 'Vira letra', OF, 150); f.texto(X(2)+A, 110, 'O número é feito<br>do próprio assunto', 62, GO, 600, lh=1.2)
        t(f, 3, A, 200, 'Depois,<br>um respiro', TE, 130); f.circulo(X(3)+900, 1200, 330, SD); return f
    def desenrola():
        f = Faixa(3, [RU, CR, GO]); papel(f, X(1)+300, 560, 2620, 560, OF, 40, 'lado'); f.circulo(X(1)+300, 840, 300, DD); f.circulo(X(1)+300, 840, 240, SD); f.circulo(X(1)+300, 840, 84, DD)
        t(f, 1, A, 130, 'Desenrola', OF, 168)
        for i, a in ((2, 'A lista corre'), (3, 'E acaba aqui')): t(f, i, 90, 640, a, TE, 92); f.ret(X(i)+90, 790, 560, 30, SD, 15); f.ret(X(i)+90, 860, 420, 30, SD, 15)
        t(f, 2, A, 130, 'De um slide', DD); t(f, 3, A, 130, 'Para o outro', DD); return f
    return [estica, enche, mede, acumula, aproxima, abre, letra, desenrola]
if __name__ == '__main__':
    k = .2; w, h = int(3*W*k), int(H*k); D = _dem(); S = Image.new('RGB', (2*w+90, 4*(h+30)+30), OF)
    for n, d in enumerate(D):
        im = d().im.resize((w, h), Image.LANCZOS); q = ImageDraw.Draw(im)
        for c in (1, 2): q.line((c*w/3, 0, c*w/3, h), fill='#ffffff', width=2)
        S.paste(im, (30+(n % 2)*(w+30), 30+(n//2)*(h+30)))
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.'); out.mkdir(parents=True, exist_ok=True); S.save(out/'composicoes.jpg', quality=90); print('pronto:', out/'composicoes.jpg')
