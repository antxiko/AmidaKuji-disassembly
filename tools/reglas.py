#!/usr/bin/env python3
"""Las reglas de Amida Kuji en Python: cada funcion repite la rutina que nombra. El azar (la fila nueva de arriba y los
enemigos que salen) no se inventa: se le pasa, o no hay. tests/test_juego.py las compara con el cartucho, paso a paso."""

FUERA = 0x30
LINEA, HUECO, PELDANO, DER, IZQ = 0x80, 0x00, 0x90, 0xA0, 0xB0
NADA, ARRIBA, DERECHA, ABAJO, IZQUIERDA = range(5)                      # lo que da 0xA716
FILA_LISA = [LINEA, HUECO] * 5 + [LINEA]


def fila(bits):
    """0xA01B: una fila de la escalera con los cinco bits de 0xBF90."""
    r, peldano = [], False
    for _ in range(5):
        if peldano:                                                     # se come un bit: nunca dos seguidos
            r += [IZQ, HUECO]
            peldano = False
        else:
            peldano = bool(bits & 1)
            r += [DER, PELDANO] if peldano else [LINEA, HUECO]
        bits >>= 1
    return r + [IZQ if peldano else LINEA]


class Juego:
    """escalera: 13 filas de 11; objs: 12 de [y, x, hacia, color]: el objeto, diez enemigos y el personaje."""

    def __init__(self, escalera, objs, subido=0, elegida=5, tope=3, puntos=0):
        self.escalera, self.objs = [list(f) for f in escalera], [list(o) for o in objs]
        self.subido, self.elegida, self.tope, self.puntos = subido, elegida, tope, puntos
        self.tocado = False

    @classmethod
    def de_memoria(cls, m):
        w = lambda a: m[a] | m[a + 1] << 8                              # noqa: E731
        g = cls([m[0xD200 + 11 * f:0xD20B + 11 * f] for f in range(13)], [m[0xD100 + 4 * i:0xD104 + 4 * i] for i in range(12)],
                w(0xD024), m[0xD035], m[0xD036], w(0xD028))
        g.tocado = m[0xD02D] != 0
        return g

    def copia(self):
        return Juego(self.escalera, self.objs, self.subido, self.elegida, self.tope, self.puntos)

    def estado(self):
        return (self.escalera, self.objs, self.subido, self.elegida, self.tope, self.puntos, self.tocado)

    def personaje(self):                                                # 0x9600
        p = self.objs[11]
        if p[1] & 7:
            p[1] += 1 if p[2] & 0xFE == 2 else -1
            if not p[1] & 7:
                self.puntos += 1                                        # 0x96B0
            return False
        if not self.subido & 3 and p[2] & 1:
            c = self.escalera[12][p[1] >> 2]
            if c in (DER, IZQ):
                p[2] = 2 if c == DER else 4
                p[1] += 1 if c == DER else -1
                return False
        self.subido += 1
        p[2] |= 1
        for o in self.objs[:11]:                                        # 0xA0AB
            if o[0] != FUERA:
                o[0] = (o[0] + 1) & 0xFF
        return True

    def enemigo(self, o, nace):                                         # 0x971F
        if o[0] == FUERA:
            if nace is None:
                return
            o[:] = [0xFC, nace, 2, 5]
        elif o[0] > FUERA:
            return
        if o[1] & 7:
            o[1] += 1 if o[2] & 0xFE == 2 else -1
            return
        if o[0] & 3 == self.subido & 3 and o[2] & 1:
            c = self.escalera[(o[0] + 4 & 0xFF) >> 2][o[1] >> 2]
            if c in (DER, IZQ):
                o[2] = 2 if c == DER else 4
                o[1] += 1 if c == DER else -1
                return
        o[0] = (o[0] + 1) & 0xFF
        o[2] |= 1

    def ocupada(self):                                                  # 0x9553
        return any(o[0] & 0xFC == self.elegida * 4 for o in self.objs)

    def manda(self, m):                                                 # 0x9500
        if m == ARRIBA:
            self.elegida -= self.elegida > 0
        elif m == ABAJO:
            self.elegida += self.elegida != 10
        elif m and not self.ocupada():
            f = self.escalera[self.elegida + 1]
            if m == DERECHA:                                            # 0x957A
                u = f[10]
                f[2:] = f[:9]
                f[0], f[1] = (DER, PELDANO) if u == IZQ else (LINEA, HUECO)
                if u == IZQ:
                    f[2], f[10] = IZQ, LINEA
            else:                                                       # 0x95B9
                u = f[0]
                f[:9] = f[2:]
                f[9], f[10] = (PELDANO, IZQ) if u == DER else (HUECO, LINEA)
                if u == DER:
                    f[8], f[0] = DER, LINEA

    def toca(self, a, b):                                               # 0x986F
        return a[0] != FUERA and abs(a[0] - b[0]) < 2 and abs(a[1] - b[1]) < 2

    def paso(self, m, nueva=None, nacen=()):
        """0x9160 y 0xA900. nueva: la fila de arriba, si toca; nacen: {enemigo: x} de los que salen."""
        if self.personaje() and not self.subido & 3:                    # 0x96A0, 0xA08F
            self.escalera = [list(nueva or FILA_LISA)] + self.escalera[:12]
        nacen = dict(nacen)
        for i in range(1, 1 + self.tope):
            self.enemigo(self.objs[i], nacen.get(i))
        self.manda(m)
        if any(self.toca(o, self.objs[11]) for o in self.objs[1:1 + self.tope]):
            self.tocado = True
        if not self.subido & 0x7F and self.tope != 6:                   # 0xA900
            self.tope += 1
