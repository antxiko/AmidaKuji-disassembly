"""Lo que se afirma del cartucho, comprobado contra sus bytes y su listado. Sin numpy ni PIL."""
import os
import re
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tools"))
import basic  # noqa: E402
import formatos as F  # noqa: E402
import reglas as R  # noqa: E402
from programa import LINEAS  # noqa: E402

INS = {}
with open(os.path.join(RAIZ, "src", "amidakuji.asm"), encoding="utf-8") as _f:
    ASM = _f.read()
for _ln in ASM.splitlines():
    _g = re.match(r"^\t(\S.*?)\s*;([0-9a-f]{4})", _ln)
    if _g and not _g.group(1).startswith("def"):
        INS[int(_g.group(2), 16)] = re.sub(r"\s+", " ", _g.group(1)).strip()
PROGRAMA = {n: s for _, _, n, s in basic.lineas(F.B)}


def quien(texto):
    return sorted(a for a, i in INS.items() if texto in i)


class Cartucho(unittest.TestCase):
    def test_cabecera_y_firma(self):
        self.assertEqual(F.B(0x8000, 16), b"AB" + bytes(6) + b"\x12\x80" + bytes(6))
        self.assertIn(b"Victor CCS", F.ROM)
        self.assertIn(b"1984 (C) by", F.ROM)
        self.assertNotIn(b"PONY", F.ROM.upper())
        self.assertEqual(F.B(0xBFCA, 7), b"\0c)JVC\0")

    def test_no_es_espejo(self):
        self.assertNotEqual(F.B(0x8000, 0x2000), F.B(0xA000, 0x2000))
        self.assertEqual((len(F.ROM), F.ROM.count(0)), (16384, 11535))


class Basic(unittest.TestCase):
    def test_el_programa(self):
        ls = basic.lineas(F.B)
        self.assertEqual([n for _, _, n, _ in ls], list(range(10, 411, 10)))
        self.assertEqual((ls[0][0], ls[-1][1]), (0x8013, 0x8523))
        self.assertEqual(sorted(LINEAS), sorted(PROGRAMA))
        for n, s in PROGRAMA.items():
            self.assertIn("DATOS basic_%d:" % n, ASM)
        self.assertEqual((PROGRAMA[200], PROGRAMA[210]), ("DEFUSR0=&H9300'INIT0", "DEFUSR1=&H9046'main1"))
        self.assertEqual(PROGRAMA[400], "POKE &HD031,DV")

    def test_el_resto_de_otro_programa(self):
        self.assertEqual(F.B(0x8523, 2), bytes(2))
        self.assertEqual(F.B(0x8525, 5), b"\xF0,DV\0")
        self.assertEqual((F.W(0x852C), F.B(0x852E)), (1570, b"\x8E"))


class Codigo(unittest.TestCase):
    def test_lo_apagado(self):
        for a in (0x9400, 0x9900, 0x9B00):
            self.assertEqual(INS[a], "ret")
        self.assertEqual((INS[0x944C], INS[0x944E]), ("ld a,0fch", "ld (0d101h),a"))
        self.assertEqual(quien("(0d033h),a"), [0x93B9, 0x9449])        # cero objetos por salir

    def test_a_lo_muerto_no_llega_nadie(self):
        saltos = {int(m.group(1), 16) for i in INS.values() for m in [re.search(r"(?:call|jp) (?:\w+,)?0?([0-9a-f]{4})h", i)] if m}
        self.assertFalse(saltos & {0x9000, 0x911D, 0x9401, 0x9901, 0x9B01, 0xA3D0, 0xA5EE, 0xA729})

    def test_la_velocidad_no_cambia(self):
        self.assertEqual(quien("(0d050h)"), [0x936A, 0xA909, 0xA912])
        self.assertEqual(INS[0x91C0], "ld bc,04000h")

    def test_valores_que_no_lee_nadie(self):
        for d in ("09012h", "09013h", "09014h", "09015h", "09019h"):
            self.assertEqual(quien(d), [])
        self.assertEqual([a for a in quien("0d020h") if "hl,(" in INS[a]], [])
        self.assertEqual(quien("(0d030h)"), [0x913D, 0x9141])

    def test_la_musica_pierde_una_nota(self):
        self.assertEqual([INS[a] for a in (0xA818, 0xA819)], ["ld a,(hl)", "or a"])
        self.assertEqual((INS[0xA81C], INS[0xA81F]), ("ld hl,0b000h", "ld e,a"))


class Datos(unittest.TestCase):
    def test_musica(self):
        self.assertEqual((F.B(0xB000, 256).index(0), F.B(0xB100, 64).index(0)), (240, 39))

    def test_filas(self):
        c = F.B(0xBF90, 16)
        self.assertEqual((c.count(0), len(set(c))), (6, 11))
        for b in c:
            f = R.fila(b)
            self.assertEqual(sum(x == R.DER for x in f), bin(b).count("1"))
            self.assertEqual([i for i in range(5) if f[2 * i] == R.DER], [i for i in range(5) if b >> i & 1])

    def test_el_objeto_no_tiene_dibujo(self):
        self.assertEqual(F.B(0xBC00, 256), b"\xFF" * 256)

    def test_textos(self):
        self.assertEqual([F.B(a, 8).split(b"\0")[0] for a in (0xBFC0, 0xBFC4, 0xBFE7, 0xBFEC)], [b"HI-", b"SCORE", b"GAME", b"OVER"])


if __name__ == "__main__":
    unittest.main()
