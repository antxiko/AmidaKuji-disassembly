"""Lo que se cuenta del juego, contra el cartucho ejecutado en tools/cartucho_run.py. Hace falta una BIOS de MSX1 con su BASIC
(32 KB). El azar es la BIOS: los numeros que dependen de el se buscan, no se dan por fijos."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
import pantallas as P  # noqa: E402
import reglas as R  # noqa: E402
from cartucho_run import bios  # noqa: E402
from escenas import con_objeto  # noqa: E402
from imagenes import arranque  # noqa: E402
from partida import Partida, mejor  # noqa: E402
from vdp import tela  # noqa: E402

if not bios():
    raise RuntimeError("hace falta la ROM de una BIOS de MSX1 con su BASIC: ponla en la variable MSX_BIOS")


def ve(g):
    return tela(bytes(g.vdp.vram), bytes(g.vdp.regs))


def en_la_portada():
    g = Partida()
    g.a_la_portada()
    return g


class Portada(unittest.TestCase):
    def test_portada_arranque_y_any_key(self):
        """Punto por punto. RETURN y el 1 no hacen nada, aunque diga "any key"; un cursor, si."""
        g = en_la_portada()
        self.assertEqual(ve(g), tela(bytes(P.portada()), P.REGS))
        for t in ("return", "1"):
            g.pulsa(t)
            for _ in range(60):
                g.un_cuadro()
                self.assertNotIn(0x9300, g.ejecutado)
        g.pulsa("izq")
        g.hasta_pc(0x9300)
        t = g.segundos()
        self.assertEqual(g.mem[0xD031], 0)
        g.hasta_pc(0x9046)
        self.assertEqual(ve(g), tela(bytes(arranque()), P.REGS))
        self.assertEqual(g.w(0xD02A), 100)
        g.hasta_pc(0x9160)
        print("\n  de la portada a la partida: %.2f s" % (g.segundos() - t))

    def test_el_mando_del_puerto_1(self):
        g = en_la_portada()
        g.mandos[0] = 0xEF                                             # el boton
        g.hasta_pc(0x9160)
        self.assertEqual(g.mem[0xD031], 1)
        g.mandos[0] = 0xFE                                             # arriba
        g.hasta_pc(0x91B8)
        self.assertEqual(g.mem[0xD035], 4)


class Partidas(unittest.TestCase):
    def test_reglas_y_pantalla(self):
        """450 pasos jugados: cada uno como tools/reglas.py, y cada pantalla como la de tools/pantallas.py."""
        g = en_la_portada()
        g.empieza()
        mal = pintadas = 0
        lineas, topes, tiempos = [0] * 6, set(), []
        for n in range(450):
            antes, t = g.juego(), g.segundos()
            r, bien = g.paso_cotejado(mejor(antes))
            mal += not bien
            self.assertEqual(r, 0x9160)
            d = g.juego()
            tiempos.append(g.segundos() - t)
            topes.add((d.subido, d.tope))
            for i in range(1, 11):
                if d.objs[i][0] == 0xFD and antes.objs[i][0] in (0x2F, 0x30):
                    lineas[d.objs[i][1] // 8] += 1
            if n % 25 == 0:
                g.hasta_pc(0x91B8)
                d = g.juego()
                v = P.partida(d, g.w(0xD028), g.w(0xD02A), g.mem[0xD02E])
                pintadas += ve(g) == tela(bytes(v), P.REGS)
                g.hasta_pc(0x9160)
        self.assertEqual((mal, pintadas), (0, 18))
        self.assertLess(sum(tiempos[-100:]) / sum(tiempos[:100]), 1.1)  # no se acelera
        self.assertGreater(lineas[0] + lineas[1], sum(lineas[2:]) / 2)
        print("\n  gatos por linea:", lineas, " topes:", sorted(topes)[0], [t for t in sorted(topes) if 126 <= t[0] <= 130],
              " %.3f s por paso" % (sum(tiempos) / len(tiempos)))

    def test_seis_gatos_de_golpe(self):
        """0xA900: si a los 128 pasos el pollito esta cruzando un peldano, sale un gato mas por paso, no uno cada 128."""
        g = en_la_portada()
        g.empieza()
        g.mem[0xD024] = 128                                            # CAMBIA LA MEMORIA: 128 pasos subidos, y cruzando
        g.mem[0xD12D], g.mem[0xD12E] = 1, 2
        v = []
        for _ in range(4):
            g.un_paso(R.NADA)
            v.append((g.mem[0xD024], g.mem[0xD036], g.w(0xD050)))
        self.assertEqual(v, [(128, 4, 0x3F00), (128, 5, 0x3E00), (128, 6, 0x3D00), (128, 6, 0x3C00)])

    def test_tres_vidas_game_over_y_record(self):
        """Sin tocar nada: tres vidas, GAME OVER, y el record pasa a la partida siguiente."""
        g = en_la_portada()
        g.empieza()
        g.mem[0xD028] = 150                                            # CAMBIA LA MEMORIA: 150 puntos de salida
        vidas = 0
        while g.hasta_pc(0x9149, 0x9074) == 0x9149:
            vidas += 1
        self.assertEqual(vidas, 3)
        d = g.juego()
        self.assertGreaterEqual(d.puntos, 150)
        self.assertEqual(g.w(0xD02A), d.puntos)
        g.hasta_pc(0x9085)
        v = P.partida(d, d.puntos, d.puntos, 1, True)
        self.assertEqual(bytes(v[0x1800:0x1B00]), bytes(g.vdp.vram[0x1800:0x1B00]))
        self.assertEqual(P.numero(150), "  1500")
        g.hasta_pc(0x00D5)                                             # el BASIC ya ha borrado la ultima vida
        v = P.partida(d, d.puntos, d.puntos, 0, True)
        self.assertEqual(bytes(v[0x1800:0x1B00]), bytes(g.vdp.vram[0x1800:0x1B00]))
        g.empieza()
        self.assertEqual((g.w(0xD02A), g.w(0xD028)), (d.puntos, 0))

    def test_no_se_puede_mover_la_fila_de_un_gato(self):
        g = en_la_portada()
        g.empieza()
        g.mem[0xD104:0xD108] = bytes([22, 8, 3, 5])                    # CAMBIA LA MEMORIA: un gato en la fila 5, la elegida
        f = bytes(g.mem[0xD200 + 66:0xD200 + 77])
        g.mem[0xD12E] = 2                                              # y el pollito cruzando, para que no baje nada
        g.mem[0xD12D] = 1
        g.un_paso(R.DERECHA)
        self.assertEqual(bytes(g.mem[0xD200 + 66:0xD200 + 77]), f)


class Objeto(unittest.TestCase):
    def test_no_sale_ni_quitando_los_ret(self):
        """CAMBIA LA ROM en la memoria. Sin los tres ret, 0x944E escribe la y del objeto en la x y sigue fuera."""
        g = con_objeto(reparado=False)
        ys, x = set(), set()
        for _ in range(250):
            self.assertEqual(g.un_paso(mejor(g.juego())), 0x9160)
            ys.add(g.mem[0xD100])
            x.add(g.mem[0xD101])
        self.assertEqual(ys, {R.FUERA})
        self.assertIn(0xFC, x)
        self.assertLess(g.mem[0xD033], 3)

    def test_con_la_y_en_su_sitio_sale(self):
        g = con_objeto()
        for _ in range(250):
            g.un_paso(mejor(g.juego()))
            if g.mem[0xD100] != R.FUERA:
                break
        self.assertNotEqual(g.mem[0xD100], R.FUERA)
        self.assertEqual((g.mem[0xD102], g.mem[0xD103]), (1, 15))


class Musica(unittest.TestCase):
    def test_la_voz_a_calla_al_dar_la_vuelta(self):
        g = en_la_portada()
        g.empieza()
        while g.hasta_pc(0x9160, 0xA81C, 0x9149) != 0xA81C:
            g.pulsa()
        n = len(g.psg_todo)
        g.hasta_pc(0xA83E)
        self.assertEqual([(r, v) for _, r, v in g.psg_todo[n:]], [(0, 0), (2, 0x40), (4, 0x50), (13, 0)])


if __name__ == "__main__":
    unittest.main()
