"""Tests del 3 en raya. Se ejecutan con: python -m unittest"""

import unittest

from juegos.base import Juego
from juegos.tres_en_raya import LINEAS, TresEnRaya


def partida(*movimientos):
    """Juega esos movimientos desde el principio y devuelve la posición final."""
    juego = TresEnRaya()
    for movimiento in movimientos:
        juego = juego.aplicar(movimiento)
    return juego


class TestInterfaz(unittest.TestCase):
    def test_juego_no_se_puede_crear_directamente(self):
        with self.assertRaises(TypeError):
            Juego()

    def test_tres_en_raya_es_un_juego(self):
        self.assertIsInstance(TresEnRaya(), Juego)


class TestInicio(unittest.TestCase):
    def test_posicion_inicial(self):
        juego = TresEnRaya()
        self.assertEqual(juego.turno(), "X")
        self.assertEqual(juego.movimientos_legales(), [1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.assertIsNone(juego.ganador())
        self.assertFalse(juego.terminado())


class TestAplicar(unittest.TestCase):
    def test_los_turnos_se_alternan(self):
        self.assertEqual(partida(5).turno(), "O")
        self.assertEqual(partida(5, 1).turno(), "X")

    def test_la_casilla_jugada_deja_de_ser_legal(self):
        self.assertEqual(partida(5, 1).movimientos_legales(), [2, 3, 4, 6, 7, 8, 9])

    def test_no_modifica_la_posicion_original(self):
        original = TresEnRaya()
        original.aplicar(5)
        self.assertEqual(original.movimientos_legales(), [1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.assertEqual(original.turno(), "X")

    def test_rechaza_una_casilla_ocupada(self):
        with self.assertRaises(ValueError):
            partida(5, 5)

    def test_rechaza_movimientos_que_no_existen(self):
        for movimiento in (0, 10, -1, "5", None):
            with self.subTest(movimiento=movimiento):
                with self.assertRaises(ValueError):
                    TresEnRaya().aplicar(movimiento)

    def test_no_se_puede_seguir_tras_una_victoria(self):
        with self.assertRaises(ValueError):
            partida(1, 4, 2, 5, 3).aplicar(9)


class TestFinal(unittest.TestCase):
    def test_se_gana_con_cualquier_linea(self):
        for linea in LINEAS:
            for ficha in ("X", "O"):
                with self.subTest(linea=linea, ficha=ficha):
                    tablero = "".join(
                        ficha if n in linea else " " for n in range(1, 10)
                    )
                    juego = TresEnRaya(tablero)
                    self.assertEqual(juego.ganador(), ficha)
                    self.assertTrue(juego.terminado())
                    self.assertEqual(juego.movimientos_legales(), [])

    def test_gana_x_jugando(self):
        self.assertEqual(partida(1, 4, 2, 5, 3).ganador(), "X")

    def test_gana_o_jugando(self):
        self.assertEqual(partida(1, 4, 2, 5, 9, 6).ganador(), "O")

    def test_empate(self):
        juego = partida(1, 2, 3, 5, 4, 6, 8, 7, 9)
        self.assertTrue(juego.terminado())
        self.assertIsNone(juego.ganador())
        self.assertEqual(juego.movimientos_legales(), [])

    def test_ganar_con_la_ultima_casilla_no_es_empate(self):
        juego = partida(1, 2, 3, 4, 5, 6, 8, 7, 9)
        self.assertTrue(juego.terminado())
        self.assertEqual(juego.ganador(), "X")


class TestTexto(unittest.TestCase):
    def test_muestra_fichas_y_numeros_de_casillas_libres(self):
        esperado = (
            " O | 2 | 3\n"
            "---+---+---\n"
            " 4 | X | 6\n"
            "---+---+---\n"
            " 7 | 8 | 9"
        )
        self.assertEqual(str(partida(5, 1)), esperado)


if __name__ == "__main__":
    unittest.main()
