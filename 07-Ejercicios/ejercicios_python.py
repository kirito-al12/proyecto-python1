# ejercicio 1

asignaturas = ["Filosofía", "Matemáticas", "Física", "Química", "Historia", "Español"]

print(asignaturas)

# Ejercicio 2

asignaturas = ["Filosofia", "Matematicas", "Fisica", "Quimica", "Historia", "Lengua"]

for asignatura in asignaturas:
    print(f"Yo estudio {asignatura}")

# Ejercicio 3

asignaturas = ["Filosofia", "Matematicas", "Fisica", "Quimica", "Historia", "Lengua"]
notas = []

for asignatura in asignaturas:
    nota = input(f"¿Que nota has sacado en {asignatura}? ")
    notas.append(nota)

print("\n---- Resultados ---")
for asignatura, nota in zip(asignaturas, notas):
    print(f"En {asignatura} has sacado {nota}")

# Ejercicio 4

numeros = list(range(1, 11))
numeros.reverse()

resultado = ", ".join(str(n) for n in numeros)
print(resultado)

# Ejercicio 5

abecedario = list("abcdefghijklmnñopqrstuvwxyz")

for i in range(len(abecedario) - 1, -1, -1):
    posicion = i + 1
    if posicion % 3 == 0:
        abecedario.pop(i)

print(abecedario)

# Ejercicio 6

palabra = input("Escribe una palabra: ").lower()
vocales = ["a", "e", "i", "o", "u"]

for vocal in vocales:
    cantidad = palabra.count(vocal)
    print(f"La vocal '{vocal}' aparece {cantidad} veces")