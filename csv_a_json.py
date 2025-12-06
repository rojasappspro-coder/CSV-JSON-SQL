import csv
import json

def csv_a_json(archivo_csv, archivo_json):
    """Convierte un archivo CSV a un archivo JSON."""
    datos = []
    
    # Abrir el archivo CSV y leer los datos
    with open(archivo_csv, mode='r', encoding='utf-8') as file_csv:
        # csv.DictReader lee cada fila como un diccionario usando los encabezados como claves
        lector_csv = csv.DictReader(file_csv)
        for fila in lector_csv:
            datos.append(fila)

    # Escribir los datos en un archivo JSON
    with open(archivo_json, mode='w', encoding='utf-8') as file_json:
        # json.dump escribe la lista de diccionarios en formato JSON
        # indent=4 es para que el JSON sea legible
        json.dump(datos, file_json, indent=4)
    
    print(f"✅ Conversión exitosa de '{archivo_csv}' a '{archivo_json}'.")

# --- Ejemplo de uso ---
# Contenido de data_rd.csv:
# nombre,edad,ciudad
# Ana,25,Madrid
# Luis,30,Barcelona
csv_a_json('data_rd.csv', 'output_data.json')