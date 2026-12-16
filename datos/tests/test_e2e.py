import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_consulta_la_tabla_de_posiciones():
    salida = subprocess.run(
        [
            sys.executable,
            "-c",
            "from liga import cargar, tabla_posiciones; print(tabla_posiciones(cargar())[0])",
        ],
        capture_output=True,
        cwd=SCRIPT.parent,
        text=True,
        check=True,
    )

    assert "(1, 'boca-unidos', 2, 1, 1, 0, 4, 1, 3, 4)" in salida.stdout


@pytest.mark.e2e
def test_hu2_muestra_tabla_y_goles_por_fecha():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Pos Equipo" in salida.stdout
    assert "1   boca-unidos" in salida.stdout
    assert "Fecha 2: 8 goles" in salida.stdout
