import sqlite3

RUTA_DB = "tienda.db"

def conectar():
    return sqlite3.connect(RUTA_DB)

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE productos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()

def insertar_producto(nombre, precio, stock):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
            INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)
        """, (nombre, precio, stock))

    conexion.commit()
    conexion.close()

def obtener_productos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
            SELECT id, nombre, precio, stock
            FROM productos
            ORDER BY id
        """)


    productos = cursor.fetchall()
    conexion.close()
    return productos

def actualizar_producto(id_producto, nombre, precio, stock):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
            UPDATE productos
            SET nombre = ?, precio = ?, stock = ?
            WHERE id = ?
        """, (nombre, precio, stock, id_producto))

    conexion.commit()
    conexion.close()

def eliminar_producto(id_producto):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
            DELETE FROM productos
            WHERE id = ?
        """, (id_producto,))

    conexion.commit()
    conexion.close()