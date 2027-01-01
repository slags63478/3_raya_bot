#juego de 3 en raya

#Funciones
def crear_tablero():
    numero = 1
    tablero = []
    while numero <= 9:
        tablero.append(str(numero))
        numero += 1
    return tablero

def imprimir_tablero(tablero):
    print(tablero[0] + " | " + tablero[1] + " | " + tablero[2])
    print("---------")
    print(tablero[3] + " | " + tablero[4] + " | " + tablero[5])
    print("---------")
    print(tablero[6] + " | " + tablero[7] + " | " + tablero[8])

def pedir_simbolo():
    simbolo = input("Elige si serás X o O (escribe 'X' o 'O'): ").upper()
    while simbolo != "X" and simbolo != "O":
        simbolo = input("Entrada inválida. Por favor, elige 'X' o 'O': ").upper()
    return simbolo

def casillas_libres(tablero):
    libres = []
    for casilla in tablero:
        if casilla != "X" and casilla != "O":
            libres.append(casilla)
    return libres

def pedir_casilla(tablero, simbolo):
    casilla = input(f"Elige un número del 1 al 9 para colocar tu símbolo {simbolo}: ")
    while casilla not in casillas_libres(tablero):
        casilla = input("Casilla inválida u ocupada. Elige otra: ")
    return casilla

def ganador(tablero):
    combinaciones_ganadoras = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # filas
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columnas
        [0, 4, 8], [2, 4, 6]              # diagonales
    ]
    for combinacion in combinaciones_ganadoras:
        if tablero[combinacion[0]] == tablero[combinacion[1]] == tablero[combinacion[2]]:
            return tablero[combinacion[0]]
    return None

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
    eleccion = pedir_casilla(tablero, turno)
    tablero[int(eleccion) - 1] = turno
    imprimir_tablero(tablero)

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


