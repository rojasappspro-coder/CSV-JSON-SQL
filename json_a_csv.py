import csv
import json

def json_a_csv(archivo_json, archivo_csv):
    """Convierte un archivo JSON (lista de objetos) a un archivo CSV."""
    
    with open(archivo_json, mode='r', encoding='utf-8') as file_json:
        datos = json.load(file_json)

    if not datos:
        print("❌ El archivo JSON está vacío o no tiene el formato esperado (lista de objetos).")
        return
        
    # Usar las claves del primer objeto como los nombres de las columnas/encabezados del CSV
    encabezados = datos[0].keys()

    # Abrir el archivo CSV para escritura
    with open(archivo_csv, mode='w', newline='', encoding='utf-8') as file_csv:
        # csv.DictWriter usa diccionarios para escribir filas, referenciando las claves
        escritor_csv = csv.DictWriter(file_csv, fieldnames=encabezados)

        # Esto escribe la fila de encabezados
        escritor_csv.writeheader()
        
        # Escribe las filas de datos
        escritor_csv.writerows(datos)

    print(f"✅ Conversión exitosa de '{archivo_json}' a '{archivo_csv}'.")

# --- Ejemplo de uso ---
json_a_csv('data_rd.json', 'output_data_2.csv')