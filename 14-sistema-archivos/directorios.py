import os

carpeta = "./mi_carpeta"

# Crear carpeta
if not os.path.isdir(carpeta):
    os.mkdir(carpeta)
    print("Carpeta creada correctamente")
else:
    print("Ya existe el directorio")

# Eliminar carpeta (si está vacía)
# os.rmdir(carpeta)