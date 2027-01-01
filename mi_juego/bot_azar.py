#bot random
import random
from tres_en_raya import casillas_libres

def elegir_casilla(tablero):
    casillas_disponibles = casillas_libres(tablero)
    return random.choice(casillas_disponibles)
