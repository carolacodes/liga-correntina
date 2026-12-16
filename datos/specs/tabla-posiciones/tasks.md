# Tareas: Tabla de posiciones

**Módulo:** datos
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): tests CA-1 a CA-3 en `tests/test_liga.py`. Confirmado: 3 fallos por funcionalidad ausente; el test original pasó.
- [x] T2 **Verde** (codeador): agregar `sql/posiciones.sql` y lo mínimo en `liga.py`. Confirmado: 4 unitarios pasan.
- [x] T3 **Prueba humana** (persona): OK recibido; tabla y goles por fecha verificados manualmente.
- [x] T4 **E2E** (testeador): E2E HU-1 y HU-2 agregados y aprobados; 3 E2E pasan.
- [x] T5 **Cierre y documentación** (codeador): `README.md` actualizado y `spec.md` marcada como implementada.

## Registro de pruebas

- RED: `python -m pytest -m "not e2e" -p no:cacheprovider` → 3 fallos esperados por falta de tabla y salida; 1 test original pasó.
- Corrección autorizada: las expectativas iniciales asignaban 6 puntos a `mandiyu`; el CSV confirma 4. Los equipos sin jugar, con diferencia 0, preceden a los equipos con diferencia negativa.
- GREEN: el mismo comando → 4 pasaron, 1 E2E quedó excluido.
