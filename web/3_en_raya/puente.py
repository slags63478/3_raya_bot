"""Une la página con los archivos de 3_en_raya/.

Aquí no hay reglas ni estrategia: todo se le pregunta a tres_en_raya.py y al
bot elegido. La página llama a estas funciones y recibe el estado como JSON.
"""

import importlib
import inspect
import json
from itertools import combinations

from tres_en_raya import casillas_libres, crear_tablero, ganador

partida = {}


def nueva_partida(persona, nombre_bot, limite=None):
    partida["tablero"] = crear_tablero()
    partida["persona"] = persona
    partida["bot"] = "O" if persona == "X" else "X"
    partida["nombre_bot"] = nombre_bot
    partida["limite"] = limite
    partida["elegir"] = importlib.import_module(nombre_bot).elegir_casilla
    return estado()


def juega_persona(casilla):
    return poner(casilla, partida["persona"])


def juega_bot():
    # El bot recibe una copia, para que no pueda cambiar la partida.
    argumentos = [partida["tablero"].copy(), partida["bot"]]
    # bot_azar solo pide el tablero; los demás piden también su símbolo.
    if len(inspect.signature(partida["elegir"]).parameters) == 1:
        argumentos.pop()
    if partida["limite"] is not None:
        argumentos.append(partida["limite"])
    casilla = partida["elegir"](*argumentos)
    if casilla not in casillas_libres(partida["tablero"]):
        raise ValueError(
            f"{partida['nombre_bot']} eligió {casilla!r}, que no es una casilla libre"
        )
    return poner(casilla, partida["bot"])


def poner(casilla, simbolo):
    if casilla in casillas_libres(partida["tablero"]):
        partida["tablero"][int(casilla) - 1] = simbolo
    return estado()


def estado():
    tablero = partida["tablero"]
    gana = ganador(tablero)
    return json.dumps({
        "tablero": tablero,
        "libres": casillas_libres(tablero),
        "ganador": gana,
        "terminado": gana is not None or not casillas_libres(tablero),
        "lineas": lineas_ganadoras(tablero, gana),
    })


def lineas_ganadoras(tablero, simbolo):
    """Busca qué tríos del ganador forman línea, probándolos con ganador()."""
    suyas = [i for i, casilla in enumerate(tablero) if casilla == simbolo]
    lineas = []
    for trio in combinations(suyas, 3):
        prueba = crear_tablero()
        for i in trio:
            prueba[i] = simbolo
        if ganador(prueba) is not None:
            lineas.append(trio)
    return lineas
