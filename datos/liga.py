import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).parent


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def tabla_posiciones(base: sqlite3.Connection) -> list[tuple]:
    """Devuelve la tabla de posiciones del torneo."""
    return consultar(base, "posiciones")


def imprimir_posiciones(base: sqlite3.Connection) -> None:
    """Imprime la tabla de posiciones en consola."""
    print("Pos Equipo       PJ PG PE PP GF GC DG Pts")
    for posicion, equipo, *estadisticas in tabla_posiciones(base):
        print(f"{posicion:<3} {equipo:<12}", *estadisticas)


if __name__ == "__main__":
    base = cargar()
    imprimir_posiciones(base)
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
