#!/usr/bin/env python3
"""Las pantallas de Amida Kuji dibujadas desde la ROM: cada metodo repite lo que hacen el BASIC o la rutina que nombra. Las
letras son las de la BIOS del MSX (variable MSX_BIOS). No se ejecuta el cartucho: tests/test_juego.py compara estas pantallas
con las que pinta el."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formatos as F  # noqa: E402
from vdp import imagen  # noqa: E402

REGS = bytes([0x02, 0xE2, 0x06, 0xFF, 0x03, 0x36, 0x07, 0x05])          # SCREEN 2 con sprites de 16 x 16, COLOR 15,5,5
NOMBRES, COLORES, DIBUJOS, ATRIBUTOS, SPRITES = 0x1800, 0x2000, 0x0000, 0x1B00, 0x3800
LETRAS = None


def letras():
    global LETRAS
    if LETRAS is None:
        from cartucho_run import bios
        b = bios()
        assert b, "hace falta la ROM de una BIOS de MSX1 (variable MSX_BIOS)"
        a = b[4] | b[5] << 8                                            # CGTABL
        LETRAS = b[a:a + 0x800]
    return LETRAS


def portada():
    """Lineas 70 a 120 del BASIC."""
    v = bytearray(0x4000)
    v[COLORES:COLORES + 0x1800] = b"\xF5" * 0x1800
    v[NOMBRES:NOMBRES + 0x300] = bytes(range(256)) * 3
    v[NOMBRES + 0x100:NOMBRES + 0x200] = b" " * 256
    v[COLORES + 0x800:COLORES + 0x900] = b"\x9F" * 256
    for i in range(2):
        for j in range(16):
            v[NOMBRES + 0x108 + 32 * i + j] = 16 * i + j
    v[DIBUJOS + 0x800:DIBUJOS + 0x900] = F.B(0xB700, 256)
    for k, c in enumerate("hit any key"):                               # PRINT #1: letra a letra, en (88,160)
        a = DIBUJOS + 20 * 256 + 88 + 8 * k
        v[a:a + 8] = letras()[8 * ord(c):8 * ord(c) + 8]
    for k in range(32):
        v[ATRIBUTOS + 4 * k] = 209
    return v


def graficos(v=None):
    """0xA500: letras, escalera, rotulo, sprites y colores."""
    v = bytearray(0x4000) if v is None else v
    for t in range(0, 0x1800, 0x800):
        d, c = DIBUJOS + t, COLORES + t
        v[d + 0x100:d + 0x400] = letras()[0x100:0x400]
        v[c + 0x100:c + 0x400] = F.B(0x901C) * 0x300
        for i in range(4):
            v[d + 0x400 + 0x80 * i:d + 0x480 + 0x80 * i] = F.B(0xB900 + 0x40 * i, 0x40) * 2
        for i in range(8):
            v[c + 0x400 + 0x80 * i:c + 0x480 + 0x80 * i] = F.B(0x901B) * 0x40 + F.B(0xBF80, 16) * 4
        v[d:d + 0x100] = F.B(0xB800, 0x100)
        v[c:c + 0x100] = b"\x11" * 0x40 + b"\xA5" * 0x40 + F.B(0x901D) * 0x80
    v[SPRITES:SPRITES + 0x500] = F.B(0xBB00, 0x500)
    return v


def numero(n):
    """0xA687."""
    s = "%05d0" % n
    k = len(s[:5]) - len(s[:5].lstrip("0"))
    return " " * k + s[k:]


def sprite_yx(o):                                                       # 0xA2FF
    return [0xC0 if o[0] == 0x30 else (o[0] * 4 - 16) & 0xFF, (o[1] * 4 + 8) & 0xFF]


def partida(g, puntos, record, vidas, final=False):
    """0xA200, 0xA430, 0xA28A y 0xA31B. g: un reglas.Juego; vidas, las dibujadas."""
    v = graficos()
    p = bytearray(b" " * 0x340 + bytes(0x80))                           # 0xD300
    fase = g.subido & 3
    for f in range(13):
        for media in range(2):
            a = 1 + 32 * (fase >> 1) + 64 * f + 32 * media
            for i, c in enumerate(g.escalera[f]):
                if c:
                    c += (g.subido & 1) + 4 * media
                p[a + 2 * i], p[a + 2 * i + 1] = c, c + 2 if c else 0
    a = 0x41 + 32 * (2 * g.elegida + (fase >> 1))
    for i in range(a, a + 22):
        if p[i]:
            p[i] += 8

    def texto(d, s):
        p[d - 0xD300:d - 0xD300 + len(s)] = s if isinstance(s, bytes) else s.encode("ascii")

    def cadena(d, a):
        texto(d, F.B(a, 16).split(b"\0")[0])
    cadena(0xD378, 0xBFC0)
    cadena(0xD39A, 0xBFC4)
    cadena(0xD43A, 0xBFC4)
    for k in range(vidas):
        cadena(0xD4DD - 2 * k, 0xBFE1)
        cadena(0xD4FD - 2 * k, 0xBFE4)
    cadena(0xD558, 0xBFD1)
    cadena(0xD578, 0xBFD9)
    cadena(0xD619, 0xBFCA)
    texto(0xD3D9, numero(record))
    texto(0xD479, numero(puntos))
    if final:
        cadena(0xD5B9, 0xBFE7)
        cadena(0xD5DB, 0xBFEC)
    v[NOMBRES:NOMBRES + 0x300] = p[0x40:0x340]
    s = []
    o = g.objs[0]
    s += sprite_yx(o) + [{1: 0x30, 2: 0x34, 3: 0x38}.get(o[2], 0x3C), 15]
    for i, o in enumerate(g.objs[1:12]):
        d = ((o[1] * 4 + 8 - 8) & 4) + (8 if o[2] < 4 else 0)
        s += sprite_yx(o) + [d + (0x10 if i < 10 else 0), o[3]]
    s += [0xD0]
    v[ATRIBUTOS:ATRIBUTOS + len(s)] = bytes(s)
    return v


def foto(v, escala=1):
    return imagen(bytes(v), REGS, escala)
