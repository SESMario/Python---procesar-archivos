from datetime import date, datetime
from dotenv import load_dotenv, set_key
import os

contador = 0

load_dotenv()
fechaDia = os.getenv("fechaDia")
fecha = str(date.today())
fecha_actual = datetime.now().strftime("%Y%m%d")

def hora_actual_formateada():
    ahora = datetime.now()
    return ahora.strftime('| %Y%m%d %I:%M:%S') + f":{ahora.microsecond // 1000:03d} " + ahora.strftime("%p") + " |"

archivo_actual = f"{fechaDia}.txt"  # Cambia por tu archivo real o la ruta completa

_, extension = os.path.splitext(archivo_actual)
nuevo_nombre = f"{fecha_actual}{extension}"

num_lineas = 5

lineas_validas = []

if os.path.exists(archivo_actual):
    with open(archivo_actual, "r") as archivo:
        for linea in archivo:
            if not linea.startswith("Total de lineas:"):
                lineas_validas.append(linea)

# Reescribir archivo sin los totales previos
with open(archivo_actual, "w") as archivo:
    archivo.writelines(lineas_validas)

# Ajustar contador real antes de escribir nuevas líneas
contador = len(lineas_validas)

# Escribir nuevas líneas
with open(archivo_actual, "a") as archivo:
    for i in range(num_lineas):
        archivo.write(hora_actual_formateada() + str(i) + " Registro CIFRAS. ACEPTADO\n")
        contador += 1
        if (i+1) % 100_000 == 0:
            print(f"Generadas {i+1} líneas...")

# TOTAL FINAL ÚNICO (solo uno)
with open(archivo_actual, "a") as archivo:
    archivo.write("Total de lineas:" + str(contador) + "\n")
    
directorio = os.path.dirname(archivo_actual)
nueva_ruta = os.path.join(directorio, nuevo_nombre)

# Renombrar el archivo
os.rename(archivo_actual, nueva_ruta)

# Actualizar variable en .env
set_key(".env", "fechaDia", fecha_actual, quote_mode="never")

print(f"Archivo renombrado como: {nuevo_nombre}")
