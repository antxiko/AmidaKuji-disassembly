#!/usr/bin/env python3
"""Las imagenes fijas, dibujadas desde la ROM sin ejecutar el cartucho (partida.png y game_over.png las deja tools/escenas.py).

Uso: imagenes.py <carpeta>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formatos as F  # noqa: E402
import pantallas as P  # noqa: E402
import reglas as R  # noqa: E402
from escenas import figura  # noqa: E402
from vdp import PALETA  # noqa: E402
from PIL import Image  # noqa: E402


def lienzo(w, h, fondo):
    im = Image.new("P", (w, h), fondo)
    im.putpalette([v for c in PALETA for v in c] + [0] * 720)
    return im


def letra(v, n, tercio=1):
    """Una letra de SCREEN 2 con sus colores."""
    im = lienzo(8, 8, 1)
    a = 0x800 * tercio + 8 * n
    for y in range(8):
        d, c = v[P.DIBUJOS + a + y], v[P.COLORES + a + y]
        for x in range(8):
            im.putpixel((x, y), c >> 4 if d & (0x80 >> x) else c & 15)
    return im


def bloque(v, filas, tercio=1):
    im = lienzo(8 * len(filas[0]), 8 * len(filas), 1)
    for y, f in enumerate(filas):
        for x, n in enumerate(f):
            im.paste(letra(v, n, tercio), (8 * x, 8 * y))
    return im


def grande(im, z):
    return im.resize((im.width * z, im.height * z), 0)


def casilla(c, alta, fase=0):
    """Dos letras por dos de una casilla: 0xA253. alta: la mitad de arriba, resaltada."""
    if not c:
        return [[0, 0], [0, 0]]
    return [[c + fase + (8 if alta and not m else 0) + 4 * m + 2 * k for k in range(2)] for m in range(2)]


def fila(f, alta=False):
    q = [casilla(c, alta) for c in f]
    return [sum((c[m] for c in q), []) for m in range(2)]


def arranque():
    """Entre USR0 y USR1: la portada con los graficos ya cambiados y los sprites de 0xBF00."""
    v = P.graficos(P.portada())
    v[P.ATRIBUTOS:P.ATRIBUTOS + 0x80] = F.B(0xBF00, 0x80)
    return v


def main(d):
    os.makedirs(d, exist_ok=True)
    d += "/"
    p, g = P.portada(), P.graficos()
    P.foto(p, 2).save(d + "portada.png")
    grande(bloque(p, [range(16), range(16, 32)]), 4).save(d + "logo.png")
    P.foto(arranque(), 2).save(d + "arranque.png")
    grande(bloque(g, [range(0x10, 0x17), range(0x18, 0x1F)], 2), 4).save(d + "amida.png")
    grande(bloque(g, [[8, 10], [9, 11]]), 4).save(d + "vida.png")
    im = lienzo(4 * 80 - 16, 144, 15)
    for i, c in enumerate((R.LINEA, R.PELDANO, R.DER, R.IZQ)):
        for alta in range(2):
            im.paste(grande(bloque(g, casilla(c, alta)), 4), (80 * i, 80 * alta))
    im.save(d + "casillas.png")
    im = lienzo(2 * (11 * 16 + 16) - 16, 8 * 24 - 8, 5)                 # las 16 combinaciones: 0 a 7 y 8 a 15
    for i, b in enumerate(F.B(0xBF90, 16)):
        im.paste(bloque(g, fila(R.fila(b))), ((i // 8) * 192, (i % 8) * 24))
    grande(im, 2).save(d + "combinaciones.png")
    for nombre, a, color in (("pollito_dibujos", 0xBB00, 10), ("gato_dibujos", 0xBB80, 5)):
        im = lienzo(4 * 80 - 16, 64, 15)
        for i in range(4):
            im.paste(figura(a + 32 * i, color), (80 * i, 0))
        im.save(d + nombre + ".png")
    im = lienzo(144, 64, 1)
    im.paste(figura(0xBC80, F.B(0x901E)[0]), (0, 0))
    im.paste(figura(0xBCE0, F.B(0x901F)[0]), (80, 0))
    im.save(d + "objeto_dibujos.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/imagenes")
