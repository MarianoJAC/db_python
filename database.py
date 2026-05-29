import sqlite3

# Nombre de la base de datos
DB_NAME = "Usuarios"

def get_connection():
    """Establece y devuelve una conexión a la base de datos."""
    return sqlite3.connect(DB_NAME)

def crear_tabla():
    """Crea la tabla DATOSUSUARIOS si no existe."""
    conexion = get_connection()
    cursor = conexion.cursor()
    try:
        cursor.execute('''
            CREATE TABLE DATOSUSUARIOS (
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                NOMBRE_USUARIO VARCHAR(50),
                PASSWORD VARCHAR (50),
                APELLIDO VARCHAR (10),
                DIRECCION VARCHAR (50),
                COMENTARIOS VARCHAR (100)
            )
        ''')
        conexion.commit()
        return True
    except sqlite3.OperationalError:
        # La tabla ya existe o hay un error operacional
        return False
    finally:
        conexion.close()

def insertar_usuario(datos):
    """Inserta un nuevo registro en la tabla."""
    conexion = get_connection()
    cursor = conexion.cursor()
    try:
        cursor.execute("INSERT INTO DATOSUSUARIOS VALUES(NULL, ?, ?, ?, ?, ?)", datos)
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al insertar: {e}")
        return False
    finally:
        conexion.close()

def obtener_usuario(user_id):
    """Busca y devuelve un usuario por su ID."""
    conexion = get_connection()
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT * FROM DATOSUSUARIOS WHERE ID=?", (user_id,))
        usuario = cursor.fetchone()
        return usuario
    except Exception as e:
        print(f"Error al leer: {e}")
        return None
    finally:
        conexion.close()

def actualizar_usuario(datos):
    """Actualiza los datos de un usuario existente."""
    conexion = get_connection()
    cursor = conexion.cursor()
    try:
        # Datos esperados: (nombre, password, apellido, direccion, comentarios, id)
        cursor.execute("UPDATE DATOSUSUARIOS SET NOMBRE_USUARIO=?, PASSWORD=?, APELLIDO=?, DIRECCION=?, COMENTARIOS=? WHERE ID=?", datos)
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al actualizar: {e}")
        return False
    finally:
        conexion.close()

def eliminar_usuario(user_id):
    """Elimina un registro basado en el ID."""
    conexion = get_connection()
    cursor = conexion.cursor()
    try:
        cursor.execute("DELETE FROM DATOSUSUARIOS WHERE ID=?", (user_id,))
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al eliminar: {e}")
        return False
    finally:
        conexion.close()
