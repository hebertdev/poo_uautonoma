import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "sistema_intervenciones.db"
SCHEMA_PATH = Path("data") / "schema.sql"

def inicializar_bd():
    # Crear carpeta data si no existe
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())

if __name__ == "__main__":
    inicializar_bd()
    print("Base de datos creada en 'data/sistema_intervenciones.db'")