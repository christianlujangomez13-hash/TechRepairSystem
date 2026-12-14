
import sqlite3
from pathlib import Path

# Ruta de la base de datos en la carpeta principal
RUTA_DB = Path(__file__).resolve().parent.parent / "techrepair.db"


def conectar():
    conexion = sqlite3.connect(RUTA_DB)
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def crear_tablas():

    conexion = conectar()
    cursor = conexion.cursor()

    # Tabla de clientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            correo TEXT NOT NULL
        )
    """)

    # Tabla de equipos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS equipos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            cliente_id INTEGER,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)

    # Tabla de órdenes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ordenes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT NOT NULL,
            estado TEXT NOT NULL,
            equipo_id INTEGER,
            FOREIGN KEY (equipo_id) REFERENCES equipos(id)
        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos creada correctamente.")
    print("Tablas: clientes, equipos y ordenes.")
    print(f"Ubicacion: {RUTA_DB}")


if __name__ == "__main__":
    crear_tablas()
