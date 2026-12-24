#!/usr/bin/env python3
"""Los cuatro sonidos de Amida Kuji: lo que el cartucho ejecutado escribe en el PSG, con la hora de cada escritura. La tonada de
GAME OVER mete tres acordes en cada cuadro, asi que se reparte en 1.920 trozos por segundo y no en 60.

Uso: sonidos.py <carpeta_mp3>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cartucho_run import CICLOS_CUADRO  # noqa: E402
from partida import TECLA, Partida, mejor  # noqa: E402

HZ = 1920
SEGUNDO = CICLOS_CUADRO * 60


def ahora(g):
    return g.cuadro * CICLOS_CUADRO + g.ciclos


def trozo(g, desde, hasta):
    """Lo escrito entre dos ciclos, en trozos; delante, como estaban los registros."""
    regs = {}
    v = [[] for _ in range((hasta - desde) * HZ // SEGUNDO + 1)]
    for t, r, x in g.psg_todo:
        if t < desde:
            regs[r] = x
        elif t < hasta:
            v[(t - desde) * HZ // SEGUNDO].append((r, x))
    return v, regs


def captura():
    """{nombre: (trozos, registros de antes)}. Cada uno, de donde empieza a donde acaba en el listado."""
    r = {}
    g = Partida()
    g.a_la_portada()
    g.empieza()
    a = ahora(g)
    vueltas = 0
    while vueltas < 2:                                                  # la musica: dos vueltas enteras, jugando
        p = g.hasta_pc(0x9160, 0xA81C, 0x9149)
        assert p != 0x9149
        if p == 0xA81C:
            vueltas += 1
        else:
            g.pulsa(*TECLA[mejor(g.juego())])
    fin = ahora(g)
    r["musica"] = trozo(g, a, fin)
    g.pulsa()
    for nombre, desde, hasta in (("vida_perdida", 0x9C00, 0x9C0F), ("game_over", 0x9C80, 0x9C9B)):
        if nombre == "game_over":
            g.hasta_pc(0x9149)
            g.mem[0xD02E] = 1                                           # la ultima
        g.hasta_pc(desde)
        a = ahora(g)
        g.hasta_pc(hasta)
        r[nombre] = trozo(g, a, ahora(g) + SEGUNDO // 2)
        if nombre == "game_over":
            break
    g.hasta_pc(0x00D5)
    n = len(g.psg_todo)
    a = next(t for t, k, x in g.psg_todo[r_ini(g):] if k < 6)
    g.cuadros(60)
    assert len(g.psg_todo) >= n
    r["escalas"] = trozo(g, a, ahora(g))
    return r


def r_ini(g):
    """El primer registro escrito despues de la ultima envolvente: a partir de ahi solo escribe el PLAY del BASIC."""
    return max(i for i, (t, k, x) in enumerate(g.psg_todo) if k == 13) + 1


def mp3s(carpeta):
    import psg_sintesis as ps
    os.makedirs(carpeta, exist_ok=True)
    for nombre, (c, regs) in captura().items():
        ps.a_mp3(ps.sintetiza(c, HZ, regs), os.path.join(carpeta, nombre + ".mp3"))
        print(nombre, "%.2f s," % (len(c) / HZ), sum(map(len, c)), "escrituras", flush=True)


if __name__ == "__main__":
    mp3s(sys.argv[1] if len(sys.argv) > 1 else "docs/audio")
