# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
El módulo no ofrece una tabla de posiciones del torneo. Debe calcularse desde el CSV, sin contar partidos sin jugar e incluyendo todos los equipos del dataset.

## Decisiones

- Victoria: 3 puntos; empate: 1; derrota: 0.
- Columnas: posición, equipo, jugados, ganados, empatados, perdidos, goles a favor, goles en contra, diferencia de gol y puntos.
- Orden: puntos DESC, diferencia de gol DESC, goles a favor DESC y equipo ASC.
- Los goles `NULL` no se convierten en cero: el partido se excluye de las estadísticas.
- Los equipos sin partidos jugados se incluyen con todas las estadísticas en cero.
- `python liga.py` muestra la tabla de forma legible y mantiene el resumen existente de goles por fecha.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | seguidor del torneo | consultar la tabla de posiciones | conocer el rendimiento y la ubicación de cada equipo |
| HU-2 | persona usuaria de la consola | ver la tabla al ejecutar el módulo | consultar el resultado sin escribir código |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | el CSV con partidos jugados y sin jugar | consulto posiciones | calcula las diez columnas acordadas; excluye partidos con goles `NULL` e incluye equipos sin jugar con ceros |
| CA-2 | HU-1 | equipos con estadísticas distintas o empatadas | consulto posiciones | asigna posición y ordena por puntos, diferencia de gol, goles a favor y equipo según lo acordado |
| CA-3 | HU-2 | el módulo configurado con el CSV de ejemplo | ejecuto `python liga.py` | imprime una tabla legible y conserva la salida de goles por fecha |

## Fuera de alcance
- Persistir la base de datos o modificar el CSV.
- Incorporar criterios de desempate adicionales.
