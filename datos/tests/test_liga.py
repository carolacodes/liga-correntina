import subprocess
import sys
from pathlib import Path

import liga
from liga import cargar, goles_por_fecha


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_estadisticas_e_incluye_equipos_sin_jugar():
    base = cargar()
    base.execute("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", (3, "delta", "gamma", None, None))

    assert liga.tabla_posiciones(base)[6:8] == [
        (7, "delta", 0, 0, 0, 0, 0, 0, 0, 0),
        (8, "gamma", 0, 0, 0, 0, 0, 0, 0, 0),
    ]


def test_ca2_ordena_y_asigna_posiciones():
    assert liga.tabla_posiciones(cargar()) == [
        (1, "boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4),
        (2, "sportivo", 2, 1, 1, 0, 3, 1, 2, 4),
        (3, "camba-cua", 2, 1, 1, 0, 4, 3, 1, 4),
        (4, "mandiyu", 2, 1, 1, 0, 2, 1, 1, 4),
        (5, "alvear", 2, 1, 0, 1, 1, 3, -2, 3),
        (6, "boca", 2, 0, 2, 0, 3, 3, 0, 2),
        (7, "river", 2, 0, 0, 2, 1, 3, -2, 0),
        (8, "curupay", 2, 0, 0, 2, 0, 3, -3, 0),
    ]


def test_ca3_imprime_tabla_y_goles_por_fecha():
    resultado = subprocess.run(
        [sys.executable, "liga.py"],
        capture_output=True,
        check=False,
        text=True,
        cwd=Path(__file__).parent.parent,
    )

    assert resultado.returncode == 0
    assert "Pos Equipo" in resultado.stdout
    assert "1   boca-unidos" in resultado.stdout
    assert "Fecha 1: 10 goles" in resultado.stdout
