#!/usr/bin/env python3
"""El cartucho ejecutado y jugado con los cursores. Las direcciones, del listado:

  0x8496   linea 350 del BASIC: espera un cursor, la barra o el mando
  0x9160   empieza un paso del juego: aqui se decide que cursor se pulsa. 0x9500 lo lee una vez por paso
  0x91B8   la pantalla del paso ya esta en la VRAM
  0x9149   una vida menos
Para elegir se prueban en tools/reglas.py las filas que se pueden correr y se queda la que mas dura sin choque y mas puntua.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reglas as R  # noqa: E402
from cartucho_run import CICLOS_CUADRO, Cartucho  # noqa: E402

TECLA = {R.NADA: (), R.ARRIBA: ("arriba",), R.DERECHA: ("der",), R.ABAJO: ("abajo",), R.IZQUIERDA: ("izq",)}


def mejor(j, lejos=90):
    """El cursor de este paso: (fila, cuantas veces, hacia donde) de lo mejor que encuentra."""
    planes = [(j.elegida, 0, 0)]
    for f in range(11):
        for n in (1, 2, 3):
            planes += [(f, n, R.DERECHA), (f, n, R.IZQUIERDA)]
    mejor_nota, orden = None, R.NADA
    for f, n, h in planes:
        s, primera, quedan = j.copia(), None, n
        for t in range(lejos):
            if quedan and s.elegida != f:
                m = R.ARRIBA if f < s.elegida else R.ABAJO
            elif quedan:
                m, quedan = h, quedan - 1
            else:
                m = R.NADA
            if primera is None:
                primera = m
            s.paso(m)
            if s.tocado:
                break
        nota = ((t if s.tocado else 1000) * 10 + 30 * (s.puntos - j.puntos) - n - abs(f - j.elegida))
        if mejor_nota is None or nota > mejor_nota:
            mejor_nota, orden = nota, primera
    return orden


class Partida(Cartucho):
    def hasta_pc(self, *pcs, tope=20000):
        """Hasta que el programa llega a una de esas direcciones; se queda ahi, a mitad de cuadro."""
        n = self.cuadro
        while True:
            if self.ciclos >= CICLOS_CUADRO:
                self.ciclos -= CICLOS_CUADRO
                self.cuadro += 1
                self.pend = True
                self.al_cuadro()
                self.psg_escr = []
            if self.pend and self.puede():
                self.pend = False
                self.interrumpe()
            self.paso()
            if self.pc in pcs:
                return self.pc
            assert self.cuadro - n < tope, "no pasa por %s: pc %04X" % (["%04X" % p for p in pcs], self.pc)

    def al_cuadro(self):
        pass

    def segundos(self):
        return (self.cuadro + self.ciclos / CICLOS_CUADRO) / 60

    def w(self, a):
        return self.mem[a] | self.mem[a + 1] << 8

    def a_la_portada(self):
        """Hasta que el BASIC espera al jugador (0x8496 lo lee el interprete, no se ejecuta: la llamada a STICK)."""
        self.hasta_pc(0x00D5)

    def empieza(self, tecla="espacio"):
        self.pulsa(tecla)
        self.hasta_pc(0x9046)
        self.pulsa()
        self.hasta_pc(0x9160)

    def juego(self):
        return R.Juego.de_memoria(self.mem)

    def un_paso(self, m):
        """Desde 0x9160: pulsa, y para en 0x9160 otra vez o en 0x9149. Devuelve donde ha parado."""
        self.pulsa(*TECLA[m])
        return self.hasta_pc(0x9160, 0x9149)

    def paso_cotejado(self, m):
        """Un paso, comparado con tools/reglas.py: (donde ha parado, si coincide). El azar se le pasa hecho."""
        antes = self.juego()
        r = self.un_paso(m)
        d = self.juego()
        nacen = {i: d.objs[i][1] for i in range(1, 11) if d.objs[i][0] == 0xFD and antes.objs[i][0] in (0x2F, R.FUERA)}
        antes.paso(m, d.escalera[0], nacen)
        return r, antes.estado() == d.estado()
