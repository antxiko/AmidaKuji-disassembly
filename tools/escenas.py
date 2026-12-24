#!/usr/bin/env python3
"""Los GIF. El cartucho se ejecuta y se juega con las teclas (tools/partida.py); de cada paso se apunta como esta el juego y a que
hora, y cada imagen la dibuja tools/pantallas.py desde la ROM. Se comprueba que es la misma que hay en la VRAM: si una letra o un
sprite no coincide, falla. Las duraciones son las medidas.

Uso: escenas.py <carpeta> [escena ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import formatos as F  # noqa: E402
import pantallas as P  # noqa: E402
import reglas as R  # noqa: E402
from partida import Partida, TECLA, mejor  # noqa: E402
from vdp import Gif, PALETA, tela  # noqa: E402


class Camara:
    def __init__(self, g):
        self.g, self.v, self.ultima = g, [], None

    def foto(self, final=False, vidas=None):
        g = self.g
        v = P.partida(g.juego(), g.w(0xD028), g.w(0xD02A), g.mem[0xD02E] if vidas is None else vidas, final)
        assert bytes(v[0x1800:0x1B31]) == bytes(g.vdp.vram[0x1800:0x1B31]), "la pantalla no es la de la ROM: cuadro %d" % g.cuadro
        self.v.append((g.segundos(), P.foto(v)))

    def corta(self):
        """El instante en que la ultima deja de verse."""
        self.v.append((self.g.segundos(), None))

    def guarda(self, ruta):
        gf = Gif(1000.0)
        for (t, im), (t2, _) in zip(self.v, self.v[1:]):
            if im:
                gf.pon(im, t2 - t)
        gf.guarda(ruta)
        print(os.path.basename(ruta), len(gf), "imagenes, %.1f s" % (sum(gf.durs) / 1000), flush=True)


def nueva():
    g = Partida()
    g.a_la_portada()
    g.empieza()
    return g, Camara(g)


def paso(g, cam, m):
    g.pulsa(*TECLA[m])
    g.hasta_pc(0x91B8)
    cam.foto()
    return g.hasta_pc(0x9160, 0x9149)


def partida(d):
    """Un minuto jugado: subir, correr filas y esquivar."""
    g, cam = nueva()
    for _ in range(420):
        assert paso(g, cam, mejor(g.juego())) == 0x9160
    cam.corta()
    cam.guarda(d + "partida.gif")
    cam.v[-2][1].resize((512, 384), 0).save(d + "partida.png")


def final(d):
    """Sin tocar nada: la ultima vida, la tonada, GAME OVER, la vida que borra el BASIC y las escalas."""
    g, cam = nueva()
    while g.mem[0xD02E] != 1 or g.w(0xD024) != 0:
        g.un_paso(R.NADA) if g.pc == 0x9160 else g.hasta_pc(0x9160)
    while paso(g, cam, R.NADA) != 0x9149:
        pass
    g.hasta_pc(0x9085)
    cam.foto(True, 1)
    cam.v[-1][1].resize((512, 384), 0).save(d + "game_over.png")
    g.hasta_pc(0x00D5)                                                  # otra vez a esperar: linea 310
    cam.foto(True, 0)
    for _ in range(120):
        g.un_cuadro()
    cam.corta()
    cam.guarda(d + "final.gif")


def filas(d):
    """La fila que elige el jugador, corrida cinco veces a la derecha y cinco a la izquierda: los peldanos dan la vuelta."""
    g, cam = nueva()
    paso(g, cam, R.NADA)
    while all(f[10] != R.IZQ for f in g.juego().escalera[1:12]):        # hasta que haya una fila con peldano en el ultimo hueco
        paso(g, cam, R.NADA)
    j = g.juego()
    f = min((k for k in range(11) if j.escalera[k + 1][10] == R.IZQ), key=lambda k: abs(k - j.elegida))
    while g.mem[0xD035] != f:
        paso(g, cam, R.ARRIBA if f < g.mem[0xD035] else R.ABAJO)
    for m in (R.DERECHA, R.IZQUIERDA):
        for _ in range(5):
            assert not g.juego().ocupada()
            paso(g, cam, m)
            paso(g, cam, R.NADA)
    cam.corta()
    cam.guarda(d + "filas.gif")


def figura(a, color, fondo=1, z=4):
    from PIL import Image
    im = Image.new("P", (16, 16), fondo)
    im.putpalette([v for c in PALETA for v in c] + [0] * 720)
    b = F.B(a, 32)
    im.putdata([color if b[y + 16 * (x > 7)] & (0x80 >> x % 8) else fondo for y in range(16) for x in range(16)])
    return im.resize((16 * z, 16 * z), 0)


def andares(d):
    """El pollito y el gato: un dibujo u otro en cada paso, mientras cruzan un peldano (0xA2C9 y 0xA2E9)."""
    from PIL import Image
    for nombre, a, color in (("pollito", 0xBB00, 10), ("gato", 0xBB80, 5)):
        gf = Gif(1000.0)
        for k in range(8):
            im = Image.new("P", (144, 64), 1)
            im.putpalette([v for c in PALETA for v in c] + [0] * 720)
            im.paste(figura(a + 32 * (k & 1), color), (0, 0))
            im.paste(figura(a + 64 + 32 * (k & 1), color), (80, 0))
            gf.pon(im, 0.122)
        gf.guarda(d + nombre + ".gif")
        print(nombre + ".gif", len(gf), "imagenes", flush=True)


def con_objeto(reparado=True):
    """CAMBIA LA ROM en la memoria: quita los tres ret que apagan el objeto (0x9400, 0x9900 y 0x9B00), deja que salgan tres
    y, si reparado, escribe la y donde toca (0x944F: 00 en vez de 01)."""
    g = Partida()
    for a in (0x9400, 0x9900, 0x9B00):
        g.mem[a] = 0
    if reparado:
        g.mem[0x944F] = 0
    g.a_la_portada()
    g.empieza()
    g.mem[0xD033] = 3
    return g


def objeto(d):
    """El objeto que no sale, con la ROM cambiada en la memoria. tools/pantallas.py lo dibuja igual."""
    g = con_objeto()
    cam = Camara(g)
    visto = 0
    while visto < 110:
        r = paso(g, cam, mejor(g.juego()))
        if g.mem[0xD100] != R.FUERA or visto:
            visto += 1
        else:
            cam.v = cam.v[-8:]
        if r == 0x9149:
            break
    cam.corta()
    cam.guarda(d + "objeto.gif")


ESCENAS = {"partida": partida, "final": final, "filas": filas, "andares": andares, "objeto": objeto}


if __name__ == "__main__":
    d = (sys.argv[1] if len(sys.argv) > 1 else "docs/imagenes") + "/"
    os.makedirs(d, exist_ok=True)
    for e in sys.argv[2:] or ESCENAS:
        ESCENAS[e](d)
