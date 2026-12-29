"""O boletim dobrado em aviãozinho, em facetas de cor chapada. A folha é escrita em coordenadas próprias
e cada pedaço dela é deitado na asa certa por uma transformação afim, preso no contorno da faceta."""
from kit import *
LIN = '#dcc7ab'
_n = [0]
def faceta(P, fundo, dentro='', orig=None, u=None, v=None):
    """polígono P com fundo liso. dentro é SVG em coordenadas da folha: origem orig, eixo u (x) e eixo v (y)"""
    s = poli(P, fundo)
    if dentro:
        _n[0] += 1; k = f'fc{_n[0]}'
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P) + 'Z'
        s += f'<defs><clipPath id="{k}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{k})"><g transform="matrix({u[0]:.4f} {u[1]:.4f} {v[0]:.4f} {v[1]:.4f} {orig[0]} {orig[1]})">{dentro}</g></g>'
    return s
def uni(a, b):
    d = math.hypot(b[0]-a[0], b[1]-a[1]); return ((b[0]-a[0])/d, (b[1]-a[1])/d)
def grade(x, y, w, h_, cols, rows, c=LIN, sw=5):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h_}" fill="none" stroke="{c}" stroke-width="{sw}"/>'
    for i in range(1, rows): s += f'<path d="M{x} {y+h_*i/rows}H{x+w}" stroke="{c}" stroke-width="{sw}"/>'
    for f in cols: s += f'<path d="M{x+w*f} {y}V{y+h_}" stroke="{c}" stroke-width="{sw}"/>'
    return s
