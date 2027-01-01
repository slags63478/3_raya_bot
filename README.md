# 3_raya_bot
Trabajo personal para aprender a programar bots con IA y redes neuronales y hacer un bots con el cual jugar 3 en raya, todo programado en python.

## Jugar

Por consola, contra otra persona o contra un bot. Solo hace falta Python.

```
python jugar.py
```

Las casillas se numeran del 1 al 9. Empieza X.

## Tests

```
python -m unittest
```

## Archivos

- `juegos/base.py`: la interfaz común de los juegos.
- `juegos/tres_en_raya.py`: las reglas del 3 en raya.
- `jugar.py`: la partida por consola.
- `tests/`: los tests.
- `bots/`: los bots. Se prueban con `python -m bots.bot_azar`.
