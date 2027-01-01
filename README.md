# 3_raya_bot

Proyecto personal para aprender a programar bots en Python haciendo juegos. La idea es aprender practicando: primero hago el juego y después bots cada vez más difíciles de ganar. Más adelante quiero probar con redes neuronales.

**[Jugar al 3 en raya en el navegador](https://slags63478.github.io/3_raya_bot/web/)**

## Juegos

| Juego | Estado |
| --- | --- |
| 3 en raya | Se puede jugar |
| 4 en raya | Por empezar |

## Bots del 3 en raya

| Bot | Cómo juega | Estado |
| --- | --- | --- |
| Azar | Elige cualquier casilla libre | Hecho |
| Minimax | Mira todas las jugadas posibles hasta el final y nunca pierde | Hecho |
| Minimax con límite | Solo mira unas pocas jugadas, así que se le puede ganar | Pendiente |
| Alfa-beta | Juega como el minimax, pero descarta jugadas para ir más rápido | Pendiente |

## Jugar en tu PC

Hace falta Python. Los comandos se ejecutan desde la carpeta del proyecto.

Por consola, contra el bot al azar:

```
python 3_en_raya/juego.py
```

En el navegador, contra cualquiera de los bots:

```
python -m http.server 8000 --bind 127.0.0.1
```

y después abre http://localhost:8000/web/

## Carpetas

- `3_en_raya/`: las reglas, los bots y la partida por consola.
- `4_en_raya/`: reservada para el próximo juego.
- `web/`: la página. Ejecuta los mismos archivos de Python en el navegador con [Pyodide](https://pyodide.org).
