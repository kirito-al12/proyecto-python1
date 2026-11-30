"""
Listas(arrays) son colecciones o conjuntos de datos/valores, bajo
 un unico nombre.
"""

peliculas = ["Batman", "Spiderman", "El Señor de los Anillos"]
print(peliculas)

cantantes = list(("Maelo Ruiz", "Marc Anthony", "Jennifer López"))
print(cantantes)

years = list(range(2024, 2051))
print(years)

variada = ["Víctor", 30, 1.75, True, "Texto"]
print(variada)

# --- Índices y slicing ---
print(peliculas[1])
print(peliculas[-2])
print(peliculas[1:3])
print(peliculas[0:2])
print(peliculas[1:])

# Añadir elementos a una lista
peliculas[1] = "La Gran Estafa"
peliculas.append("El Hobbit")
print(peliculas)

# Recorrer una lista 
print("\n*****************Listado de películas**********************")
for pelicula in peliculas:
    print(f"\n{peliculas.index(pelicula) + 1}. {pelicula}")

# Añadir películas dinámicamente con while 
nueva_pelicula = ""
while nueva_pelicula != "parar":
    nueva_pelicula = input("Introduce la nueva película: ")
    if nueva_pelicula != "parar":
        peliculas.append(nueva_pelicula)

print("\n*****************Listado de películas**********************")
for pelicula in peliculas:
    print(f"- {pelicula}")

# --- Listas multidimensionales ---
contactos = [
    ["Carlos", "carlos@gmail.com"],
    ["Luis", "luis@gmail.com"],
    ["Sandra", "sandra@gmail.com"]
]

print("\nCorreo de Luis:", contactos[1][1])

print("\nListado de contactos:")
for contacto in contactos:
    for elemento in contacto:
        if contacto.index(elemento) == 0:
            print("Nombre: " + elemento)
        else:
            print("Email: " + elemento)
    print("")