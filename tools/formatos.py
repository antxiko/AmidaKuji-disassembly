#!/usr/bin/env python3
"""Lee la ROM de Amida Kuji: los bytes por direccion."""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORG = 0x8000
with open(os.path.join(RAIZ, "amidakuji.rom"), "rb") as _f:
    ROM = _f.read()


def B(a, n=1):
    """n bytes de la ROM desde la direccion a."""
    return ROM[a - ORG:a - ORG + n]


def W(a):
    return ROM[a - ORG] | ROM[a - ORG + 1] << 8
