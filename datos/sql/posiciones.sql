WITH equipos AS (
    SELECT local AS equipo
    FROM partidos
    UNION
    SELECT visitante AS equipo
    FROM partidos
),
resultados AS (
    SELECT local AS equipo, goles_local AS favor, goles_visitante AS contra
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
    UNION ALL
    SELECT visitante AS equipo, goles_visitante AS favor, goles_local AS contra
    FROM partidos
    WHERE goles_local IS NOT NULL AND goles_visitante IS NOT NULL
)
SELECT
    ROW_NUMBER() OVER (ORDER BY COALESCE(SUM(CASE WHEN favor > contra THEN 3 WHEN favor = contra THEN 1 ELSE 0 END), 0) DESC, COALESCE(SUM(favor - contra), 0) DESC, COALESCE(SUM(favor), 0) DESC, equipos.equipo ASC) AS posicion,
    equipos.equipo AS equipo, COUNT(resultados.equipo) AS jugados,
    COALESCE(SUM(CASE WHEN favor > contra THEN 1 ELSE 0 END), 0) AS ganados, COALESCE(SUM(CASE WHEN favor = contra THEN 1 ELSE 0 END), 0) AS empatados, COALESCE(SUM(CASE WHEN favor < contra THEN 1 ELSE 0 END), 0) AS perdidos,
    COALESCE(SUM(favor), 0) AS goles_favor, COALESCE(SUM(contra), 0) AS goles_contra, COALESCE(SUM(favor - contra), 0) AS diferencia_gol,
    COALESCE(SUM(CASE WHEN favor > contra THEN 3 WHEN favor = contra THEN 1 ELSE 0 END), 0) AS puntos
FROM equipos LEFT JOIN resultados ON equipos.equipo = resultados.equipo
GROUP BY equipos.equipo
ORDER BY puntos DESC, diferencia_gol DESC, goles_favor DESC, equipo ASC;
