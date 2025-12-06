import csv
import sqlite3

def csv_a_sql(archivo_csv, archivo_db, nombre_tabla):
    """Convierte un archivo CSV a una tabla en una base de datos SQLite."""
    
    # Conectarse a la base de datos (se crea si no existe)
    conn = sqlite3.connect(archivo_db)
    cursor = conn.cursor()

    with open(archivo_csv, mode='r', encoding='utf-8') as file_csv:
        lector_csv = csv.reader(file_csv)
                            
        # Obtener los encabezados (nombres de las columnas)
        encabezados = next(lector_csv)

        # 1. Crear la tabla:
        # Aquí asumimos que todos los campos son TEXT. En un caso real se definirían tipos.
        columnas_con_tipos = [f'"{col}" TEXT' for col in encabezados]
        declaracion_crear = f'CREATE TABLE IF NOT EXISTS {nombre_tabla} ({", ".join(columnas_con_tipos)})'
        cursor.execute(declaracion_crear)

        # 2. Insertar los datos:
        placeholders = ', '.join(['?' for _ in encabezados]) # ? son marcadores de posición para datos seguros
        declaracion_insertar = f'INSERT INTO {nombre_tabla} VALUES ({placeholders})'
        
        # Insertar todas las filas restantes
        cursor.executemany(declaracion_insertar, lector_csv)
    
    # Guardar cambios y cerrar conexión
    conn.commit()
    conn.close()
    
    print(f"✅ Conversión exitosa de '{archivo_csv}' a la tabla '{nombre_tabla}' en '{archivo_db}'.")

# --- Ejemplo de uso ---
csv_a_sql('data_rd.csv', 'database.db', 'usuarios')