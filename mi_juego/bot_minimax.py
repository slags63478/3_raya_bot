from tres_en_raya import casillas_libres, ganador

def puntuar (tablero, simbolo):
    resultado = ganador(tablero)
    if resultado == simbolo:
        return 1
    elif resultado is not None:
        return -1
    return 0

def valor(tablero, turno, simbolo):
    # si el juego terminó, devuelve la puntuación
    if ganador(tablero) is not None or len(casillas_libres(tablero)) == 0:
        return puntuar(tablero, simbolo)
    
    # Quién juega después
    if turno == "X":
        rival = "O"
    else:
        rival = "X"

    # B. Prueba cada casilla libre en una copia
    notas = []
    for casilla in casillas_libres(tablero):
        copia = tablero.copy()
        copia[int(casilla) - 1] = turno
        nota = valor(copia, rival, simbolo)
        notas.append(nota)
    
    return



print(valor(["X", "X", "3", "O", "O", "6", "X", "O", "X"], "O", "O"))   # 1
print(valor(["X", "O", "3", "4", "X", "6", "7", "8", "9"], "O", "O"))   # -1
print(valor(["1", "2", "3", "4", "5", "6", "7", "8", "9"], "X", "O"))   # 0

real = ["X", "X", "3", "O", "O", "6", "X", "O", "X"]

copia = real.copy()
copia[5] = "O"                 # imagino que el bot juega la 6

print(ganador(real))           # None: la partida real sigue
print(ganador(copia))          # O: la imaginada terminó
print(puntuar(copia, "O"))     # 1: jugar la 6 es bueno