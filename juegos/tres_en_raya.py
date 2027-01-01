"""3 en raya. Las casillas se numeran del 1 al 9, de izquierda a derecha."""

from juegos.base import Juego

VACIA = " "

LINEAS = (
    (1, 2, 3), (4, 5, 6), (7, 8, 9),  # filas
    (1, 4, 7), (2, 5, 8), (3, 6, 9),  # columnas
    (1, 5, 9), (3, 5, 7),             # diagonales
)


class TresEnRaya(Juego):
    """Los jugadores son "X" (empieza) y "O"; un movimiento es un número 1-9."""

    def __init__(self, tablero=VACIA * 9):
        # Nueve caracteres, uno por casilla: "X", "O" o un espacio.
        self.tablero = tablero

    def turno(self):
        # X empieza, así que le toca siempre que haya las mismas X que O.
        if self.tablero.count("X") == self.tablero.count("O"):
            return "X"
        return "O"

    def movimientos_legales(self):
        if self.terminado():
            return []
        return [n for n in range(1, 10) if self._casilla(n) == VACIA]

    def aplicar(self, movimiento):
        if movimiento not in self.movimientos_legales():
            raise ValueError(f"Movimiento no legal: {movimiento!r}")
        antes = self.tablero[:movimiento - 1]
        despues = self.tablero[movimiento:]
        return TresEnRaya(antes + self.turno() + despues)

    def ganador(self):
        for a, b, c in LINEAS:
            ficha = self._casilla(a)
            if ficha != VACIA and ficha == self._casilla(b) == self._casilla(c):
                return ficha
        return None

    def terminado(self):
        return self.ganador() is not None or VACIA not in self.tablero

    def __str__(self):
        # Las casillas libres muestran su número, para saber qué escribir.
        celdas = [
            str(n) if self._casilla(n) == VACIA else self._casilla(n)
            for n in range(1, 10)
        ]
        filas = [" " + " | ".join(celdas[i:i + 3]) for i in (0, 3, 6)]
        return "\n---+---+---\n".join(filas)

    def _casilla(self, numero):
        return self.tablero[numero - 1]
