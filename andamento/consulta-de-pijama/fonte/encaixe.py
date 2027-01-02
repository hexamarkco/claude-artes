"""Ajusta o início das listras à barra do blazer sem alterar a base da ficha."""
from base import AQUI, N, PERNA, W, fotografar, g_, o, perna

if __name__ == '__main__':
    # Completa só o trecho entre a cintura e o início das listras da ficha.
    cintura = perna().replace(PERNA, 'M150 1170 H330')
    encaixe = g_(
        '<clipPath id="quadril"><path d="M210 1070 H330 V1270 H300 '
        'C194 1270 157 1215 210 1070Z"/></clipPath>'
        f'<g clip-path="url(#quadril)">{cintura}</g>')
    fotografar(o + encaixe, N * W).save(AQUI / 'base-encaixe.png', optimize=True)
