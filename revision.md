# Revisión: tabla de posiciones (datos)

- HU-1: cumplida; la prueba E2E `test_hu1_consulta_la_tabla_de_posiciones` consulta la tabla desde el módulo.
- HU-2: cumplida; la prueba E2E `test_hu2_muestra_tabla_y_goles_por_fecha` verifica la salida de consola y los goles por fecha.
- CA-1: cumplido; `test_ca1_calcula_estadisticas_e_incluye_equipos_sin_jugar` comprueba equipos sin jugar con diez valores en cero y que los `NULL` no suman.
- CA-2: cumplido; `test_ca2_ordena_y_asigna_posiciones` cubre estadísticas, posiciones y los cuatro criterios de orden.
- CA-3: cumplido; `test_ca3_imprime_tabla_y_goles_por_fecha` comprueba tabla legible y la salida original.
- Flujo SDD: T1–T5 están marcadas; T3 registra el OK humano antes de T4 y la corrección de `mandiyu` (4, no 6 puntos) está justificada por el CSV y documentada.
- Hallazgo original: `sql/posiciones.sql` tenía 27 líneas y cláusulas compartidas; se corrigió sin cambiar la salida, quedando en 25 líneas y con cláusulas principales separadas.
- Verificación posterior: 4 unitarios y 3 E2E pasan; sin cambios fuera de alcance ni código aparente creado solo para tests.
