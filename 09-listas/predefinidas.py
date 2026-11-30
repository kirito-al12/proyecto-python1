cantantes = ["2Pac", "Drake", "Jennifer López", "Julio Iglesias"]
numeros = [1, 2, 5, 8, 3, 4]

# Ordenar una lista
print("Original:", numeros)
numeros.sort()
print("Ordenada:", numeros)

# Añadir elementos a una lista
cantantes.append("Don Omar")
cantantes.insert(1, "Tito Nieves")
print("Con inserciones:", cantantes)

# Eliminar elementos de la lista
cantantes.pop(1)
cantantes.remove("Don Omar")
print("Tras eliminar:", cantantes)

# Dar la vuelta
numeros.reverse()
print("Invertida:", numeros)

# Buscar dentro de una lista
print("¿Está Drake?:", "Drake" in cantantes)

# Contar elementos de la lista
print("Cantidad de cantantes:", len(cantantes))

# Contar apariciones de un valor
numeros.append(8)
print("Veces que aparece el 8:", numeros.count(8))

# Unir listas
cantantes.extend(numeros)
print("Listas unidas:", cantantes)