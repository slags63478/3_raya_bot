"""3 en raya por consola, contra otra persona o contra un bot.

Se ejecuta con: python jugar.py
"""

from bots import bot_azar
from juegos.tres_en_raya import TresEnRaya

# Para añadir otro bot, impórtalo arriba y ponlo en esta lista.
BOTS = {
    "bot_azar": bot_azar.elegir_movimiento,
}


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


def pedir_opcion(pregunta, opciones):
    """Pregunta hasta que la persona escribe una de las opciones."""
    while True:
        texto = input(pregunta).strip().lower()
        if texto in opciones:
            return texto
        print("Opciones:", *opciones)


def elegir_jugadores():
    """Devuelve la función que elige el movimiento de cada ficha."""
    nombres = list(BOTS)
    print("\n¿Contra quién juegas?")
    print("0. Otra persona")
    for numero, nombre in enumerate(nombres, start=1):
        print(f"{numero}. {nombre}")

    numeros = [str(n) for n in range(len(nombres) + 1)]
    rival = int(pedir_opcion("Elige un número: ", numeros))
    if rival == 0:
        return {"X": pedir_movimiento, "O": pedir_movimiento}

    bot = BOTS[nombres[rival - 1]]
    if pedir_opcion("¿Empiezas tú? (s/n): ", ["s", "n"]) == "s":
        return {"X": pedir_movimiento, "O": bot}
    return {"X": bot, "O": pedir_movimiento}


def jugar():
    print("3 EN RAYA (Ctrl+C para salir)")
    jugadores = elegir_jugadores()
    juego = TresEnRaya()

    while not juego.terminado():
        print(f"\n{juego}\n")
        ficha = juego.turno()
        movimiento = jugadores[ficha](juego)
        if jugadores[ficha] is not pedir_movimiento:
            print(f"El bot ({ficha}) juega {movimiento}.")
        juego = juego.aplicar(movimiento)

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
    except NotImplementedError:
        print("\nEse bot todavía no está programado.")
