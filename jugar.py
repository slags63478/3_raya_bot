"""3 en raya para dos personas por consola. Se ejecuta con: python jugar.py"""

from juegos.tres_en_raya import TresEnRaya


def pedir_movimiento(juego):
    """Pregunta hasta que la persona escribe un movimiento legal."""
    legales = juego.movimientos_legales()
    while True:
        texto = input(f"Turno de {juego.turno()}. Elige casilla: ")
        try:
            movimiento = int(texto)
        except ValueError:
            print("Tienes que escribir un número.")
            continue
        if movimiento in legales:
            return movimiento
        print("Esa casilla no vale. Libres:", *legales)


def jugar():
    juego = TresEnRaya()
    print("3 EN RAYA (Ctrl+C para salir)")

    while not juego.terminado():
        print(f"\n{juego}\n")
        juego = juego.aplicar(pedir_movimiento(juego))

    print(f"\n{juego}\n")
    if juego.ganador() is None:
        print("¡Empate!")
    else:
        print(f"¡Gana {juego.ganador()}!")


if __name__ == "__main__":
    try:
        jugar()
    except (KeyboardInterrupt, EOFError):
        print("\nPartida cancelada.")
