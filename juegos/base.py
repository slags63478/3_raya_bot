"""Interfaz común de todos los juegos."""

from abc import ABC, abstractmethod


class Juego(ABC):
    """Una posición de una partida por turnos entre dos jugadores.

    Las posiciones no se modifican: aplicar() devuelve una nueva y deja la
    original igual. Así se puede probar una jugada sin tener que deshacerla.
    """

    @abstractmethod
    def turno(self):
        """Devuelve el jugador al que le toca mover."""

    @abstractmethod
    def movimientos_legales(self):
        """Devuelve la lista de movimientos posibles (vacía si ha terminado)."""

    @abstractmethod
    def aplicar(self, movimiento):
        """Devuelve la posición que resulta de hacer ese movimiento.

        Lanza ValueError si el movimiento no es legal.
        """

    @abstractmethod
    def ganador(self):
        """Devuelve el jugador que ha ganado, o None si no hay ganador."""

    @abstractmethod
    def terminado(self):
        """Devuelve True si la partida ha acabado, por victoria o por empate."""

    @abstractmethod
    def __str__(self):
        """Devuelve el tablero como texto, listo para imprimir."""
