# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código

- `liga.py` (función pública e impresión por consola).
- `sql/posiciones.sql` (consulta solicitada por el README del módulo).

## Enfoque

- La consulta obtiene todos los equipos del CSV y agrega únicamente partidos con ambos goles informados.
- Calcula estadísticas y puntos en SQL, con ceros para equipos sin partidos jugados.
- Devuelve filas con orden determinista y posición; `liga.py` solo delega en `consultar` e imprime el resultado junto con los goles por fecha.

## Estándares que aplican

- SQL separado, con columnas explícitas, alias, CTEs si simplifican y máximo 25 líneas.
- Función pública con type hints y docstring de una línea; rutas mediante `Path`.
- Tests pytest independientes: uno por CA y nombres con el ID; datos incompletos tratados explícitamente.

## Riesgos y casos borde

- Equipos presentes solo en partidos sin jugar.
- Empates completos resueltos por nombre; resultados con `NULL` no alteran estadísticas.
