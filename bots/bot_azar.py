"""Bot que juega al azar.

Para probarlo, desde la carpeta del proyecto: python -m bots.bot_azar
"""

from juegos.tres_en_raya import TresEnRaya


def elegir_movimiento(juego):
    """Recibe la partida y devuelve la casilla que juega el bot (1-9).

    Las casillas libres están en juego.movimientos_legales().
    """
    # TODO: programa aquí tu bot y borra la línea de abajo.
    raise NotImplementedError("Falta programar elegir_movimiento")


def probar():
    """Juega una partida del bot contra sí mismo y enseña cada jugada."""
    juego = TresEnRaya()
    while not juego.terminado():
        movimiento = elegir_movimiento(juego)
        print(f"{juego.turno()} juega {movimiento}")
        juego = juego.aplicar(movimiento)
        print(f"{juego}\n")
    print("Ganador:", juego.ganador() or "nadie, empate")


if __name__ == "__main__":
    probar()
