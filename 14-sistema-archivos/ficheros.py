from io import open
import pathlib
import shutil
import os

# Abrir archivo
ruta = str(pathlib.Path().resolve()) + "/fichero_texto.txt"
archivo = open(ruta, "a+")

# Escribir en el archivo
archivo.write("Soy un texto metido desde Python\n")

# Cerrar archivo
archivo.close()

# Abrir archivo 
archivo_lectura = open(ruta, "r")

# Leer contenido 
contenido = archivo_lectura.read()
print("--- Contenido completo ---")
print(contenido)

archivo_lectura.close()

# Leer contenido y guardar en lista
archivo_lectura = open(ruta, "r")
lista = archivo_lectura.readlines()
archivo_lectura.close()

print("--- Líneas en mayúsculas ---")
for frase in lista:
    print("- " + frase.upper(), end="")

# Copiar archivo
ruta_original = str(pathlib.Path().resolve()) + "/fichero_texto.txt"
ruta_nueva = str(pathlib.Path().resolve()) + "/fichero_copiado.txt"
shutil.copyfile(ruta_original, ruta_nueva)

# Renombrar / mover archivo
ruta_renombrada = str(pathlib.Path().resolve()) + "/fichero_copiado_nuevo.txt"
shutil.move(ruta_nueva, ruta_renombrada)

# Eliminar archivo
os.remove(ruta_renombrada)
