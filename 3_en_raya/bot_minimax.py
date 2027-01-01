from tres_en_raya import casillas_libres, ganador

def puntuar (tablero, simbolo):
    resultado = ganador(tablero)
    if resultado == simbolo:
        return 1
    elif resultado is not None:
        return -1
    return 0

def valor(tablero, turno, simbolo, limite):
    # si el juego terminó, devuelve la puntuación
    if ganador(tablero) is not None or len(casillas_libres(tablero)) == 0:
        return puntuar(tablero, simbolo)
    
    if limite == 0:
        return 0
    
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
        nota = valor(copia, rival, simbolo, limite - 1)
        notas.append(nota)

    # C. Elige según de quién es el turno
    if turno == simbolo:
        return max(notas)
    else:
        return min(notas)

def elegir_casilla(tablero, simbolo, limite=9):
    if simbolo == "X":
        rival = "O"
    else:
        rival = "X"

    mejor_nota = -2
    mejor_casilla = None

    for casilla in casillas_libres(tablero):
        copia = tablero.copy()
        copia[int(casilla) - 1] = simbolo
        nota = valor(copia, rival, simbolo, limite - 1)

        if nota > mejor_nota:
            mejor_nota = nota
            mejor_casilla = casilla
    return mejor_casilla

print(elegir_casilla(["1", "2", "3", "X", "O", "O", "X", "O", "X"], "O"))   # 2
print(elegir_casilla(["X", "X", "3", "O", "O", "6", "X", "O", "X"], "O"))   # 6, gana
print(elegir_casilla(["X", "X", "3", "4", "O", "6", "7", "8", "9"], "O"))   # 3, bloquea