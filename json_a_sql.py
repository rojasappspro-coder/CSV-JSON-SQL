import json
import sqlite3

# Esta función convierte un archivo JSON a una tabla en SQLite
def json_a_sql(archivo_json, archivo_db, nombre_tabla):
    """Convierte un archivo JSON (lista de objetos) a una tabla SQLite."""
    
    try:
        conn = sqlite3.connect(archivo_db)
        cursor = conn.cursor()
    except:
        print("❌ Ocurrió un error al procesar el archivo JSON o la base de datos.")
        return

    with open(archivo_json, mode='r', encoding='utf-8') as file_json:
        # Cargar la lista de diccionarios desde el JSON
        datos = json.load(file_json)

    if not datos:
        print("❌ El archivo JSON está vacío o no tiene el formato esperado (lista de objetos).")
        return

    # Usar las claves del primer objeto JSON como nombres de las columnas
    encabezados = list(datos[0].keys())
    
    # 1. Crear la tabla (similar al ejemplo anterior):
    columnas_con_tipos = [f'"{col}" TEXT' for col in encabezados]
    declaracion_crear = f'CREATE TABLE IF NOT EXISTS {nombre_tabla} ({", ".join(columnas_con_tipos)})'
    cursor.execute(declaracion_crear)

    # 2. Insertar los datos:
    placeholders = ', '.join(['?' for _ in encabezados])
    declaracion_insertar = f'INSERT INTO {nombre_tabla} VALUES ({placeholders})'
    
    # Preparar los valores: extraemos los valores de cada diccionario en el orden de los encabezados
    valores_a_insertar = [list(fila.values()) for fila in datos]
    
    cursor.executemany(declaracion_insertar, valores_a_insertar)
    
    conn.commit()
    conn.close()
    
    print(f"✅ Conversión exitosa de '{archivo_json}' a la tabla '{nombre_tabla}' en '{archivo_db}'.")

# --- Ejemplo de uso ---
# Necesitas un archivo 'data.json' con contenido como:
# [ {"nombre": "Ana", "edad": 25, "ciudad": "Madrid"}, ...]
json_a_sql('data_rd.json', 'database_json.db', 'usuarios_json')