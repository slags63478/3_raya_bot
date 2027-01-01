#imports
from tres_en_raya import (
    crear_tablero, imprimir_tablero, pedir_simbolo,
    casillas_libres, pedir_casilla, ganador,
)
from bot_azar import elegir_casilla

#Comienzo del juego
print("Bienvenido al juego del 3 en raya!\n"
         "El tablero se representa con los números del 1 al 9, de la siguiente manera:\n"
         " 1 | 2 | 3 \n"
         "-----------\n"
         " 4 | 5 | 6 \n"
         "-----------\n"
         " 7 | 8 | 9 \n")
player_symbol = pedir_simbolo()
tablero = crear_tablero()
print("¡Comencemos el juego!\n")
imprimir_tablero(tablero)
#turnos de cada jugador
turno = player_symbol
while len(casillas_libres(tablero)) > 0:
    if turno == player_symbol:
        eleccion = pedir_casilla(tablero, turno)
    else:
        eleccion = elegir_casilla(tablero)
        print(f"El bot juega la {eleccion}:")
    tablero[int(eleccion) - 1] = turno
    imprimir_tablero(tablero)
    print()

    resultado = ganador(tablero)
    if resultado is not None:
        print(f"¡Ganó {resultado}!")
        break

    if turno == "X":
        turno = "O"
    else:
        turno = "X"

if ganador(tablero) is None:
    print("¡Empate!")