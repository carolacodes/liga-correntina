# Datos: tabla de posiciones

`tabla_posiciones` calcula la clasificación desde `data/partidos.csv`: incluye todos los equipos, excluye partidos sin jugar y ordena por puntos, diferencia de gol, goles a favor y equipo.

Ejecutá `python liga.py` para ver una tabla legible junto con los goles por fecha.

Pruebas: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.
