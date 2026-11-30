# ejercicio 1

monedas = {"Euro": "€", "Dollar": "$", "Yen": "¥"}

divisa = input("Escribe una divisa como Euro, Dollar o Yen: ").capitalize()

if divisa in monedas:
    print(f"El símbolo de {divisa} es {monedas[divisa]}")
else:
    print("La divisa no está en el diccionario.")


# Ejercicio 2

nombre = input("Nombre: ")
edad = input("Edad: ")
direccion = input("Dirección: ")
telefono = input("Teléfono: ")

persona = {
    "nombre": nombre,
    "edad": edad,
    "direccion": direccion,
    "telefono": telefono
}

print(f"{persona['nombre']} tiene {persona['edad']} años, vive en {persona['direccion']} y su numero de teléfono es {persona['telefono']}.")


# Ekercicio 3

numeros = [14, 3, 28, 7, 19, 1, 42, 9]

print("Recorriendo la lista:")
for n in numeros:
    print(n)

def lista_a_texto(lista):
    texto = ""
    for n in lista:
        texto += str(n) + " "
    return texto.strip()

print("Lista como string:", lista_a_texto(numeros))

numeros.sort()
print("Lista ordenada:", numeros)

print("Longitud de la lista:", len(numeros))

buscar = int(input("¿Qué número deseas buscar en la lista? "))
if buscar in numeros:
    print(f"El número {buscar} SÍ está en la lista.")
else:
    print(f"El número {buscar} NO está en la lista.")


# Ejercicio 4

frutas = {
    "Plátano": 2000,
    "Manzana": 1200,
    "Pera": 1000,
    "Naranja": 500
}

fruta = input("¿Qué fruta deseas? ").capitalize()

if fruta in frutas:
    kilos = float(input("¿Cuántos kilos? "))
    total = frutas[fruta] * kilos
    print(f"El precio de {kilos} kg de {fruta} es {total}")
else:
    print("Lo siento, esa fruta no está en el diccionario.")


# Ejercicio 5

meses = {
    "01": "enero", "02": "febrero", "03": "marzo", "04": "abril",
    "05": "mayo", "06": "junio", "07": "julio", "08": "agosto",
    "09": "septiembre", "10": "octubre", "11": "noviembre", "12": "diciembre"
}

fecha = input("Introduce una fecha (dd/mm/aaaa): ")
dia, mes, year = fecha.split("/")

mes_clave = mes.zfill(2)

if mes_clave in meses:
    print(f"{dia} de {meses[mes_clave]} de {year}")
else:
    print("Mes no válido.")


# Ejercicio 6

creditos = {"Matemáticas": 6, "Física": 4, "Química": 5}

for asignatura, valor in creditos.items():
    print(f"{asignatura} tiene {valor} créditos")

total_creditos = sum(creditos.values())
print(f"Total de créditos del curso: {total_creditos}")

# Ejercicio 7

persona = {}

campos = ["nombre", "edad", "sexo", "teléfono", "correo electrónico"]

for campo in campos:
    valor = input(f"Introduce tu {campo}: ")
    persona[campo] = valor
    print("Diccionario actual:", persona)

# Ejercicio 8

canasta = {}

while True:
    articulo = input("Artículo (o escribe 'fin' para terminar): ").strip()
    if articulo.lower() == "fin":
        break

    precio = float(input(f"Precio de {articulo}: "))
    canasta[articulo] = precio

print("\nLista de la compra")
print("-" * 28)
for articulo, precio in canasta.items():
    print(f"{articulo:<18} {precio:>8}")
print("-" * 28)
print(f"{'Total':<18} {sum(canasta.values()):>8}")


# Ejercicio 9

entrada = input("Introduce pares palabra:traducción separados por comas:\n")

diccionario = {}
for par in entrada.split(","):
    if ":" in par:
        espanol, ingles = par.split(":", 1)
        diccionario[espanol.strip().lower()] = ingles.strip()

frase = input("\nEscribe una frase en español para traducir:\n")
palabras = frase.split()

traduccion = []
for palabra in palabras:
    clave = palabra.lower().strip(".,¡!¿?")
    if clave in diccionario:
        traduccion.append(diccionario[clave])
    else:
        traduccion.append(palabra)

print("\nTraducción:")
print(" ".join(traduccion))

# Ejercicio 10

facturas = {}
cobrado = 0.0

while True:
    print("\nOpciones: [A] Añadir factura | [P] Pagar factura | [T] Terminar")
    opcion = input("Elige una opción: ").strip().upper()

    if opcion == "A":
        numero = input("Número de factura: ").strip()
        coste = float(input("Coste de la factura: "))
        facturas[numero] = coste

    elif opcion == "P":
        numero = input("Número de factura a pagar: ").strip()
        if numero in facturas:
            cobrado += facturas.pop(numero)
            print("Factura pagada.")
        else:
            print("Esa factura no existe o ya fue pagada.")

    elif opcion == "T":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")
        continue

    pendiente = sum(facturas.values())
    print(f"Cantidad cobrada hasta el momento: {cobrado}")
    print(f"Cantidad pendiente de cobro: {pendiente}")

# Ejercicio 11

clientes = {}

while True:
    print("\n---- MENÚ CLIENTES ---")
    print("1. Añadir cliente")
    print("2. Eliminar cliente")
    print("3. Mostrar cliente")
    print("4. Listar todos los clientes")
    print("5. Listar clientes preferentes")
    print("6. Terminar")

    opcion = input("Selecciona una opción (1-6): ").strip()

    if opcion == "1":
        nif = input("NIF del cliente: ").strip()
        nombre = input("Nombre: ").strip()
        direccion = input("Dirección: ").strip()
        telefono = input("Teléfono: ").strip()
        correo = input("Correo electrónico: ").strip()
        es_preferente = input("¿Es cliente preferente? (s/n): ").strip().lower() == "s"

        clientes[nif] = {
            "nombre": nombre,
            "dirección": direccion,
            "teléfono": telefono,
            "correo": correo,
            "preferente": es_preferente
        }
        print("Cliente añadido.")

    elif opcion == "2":
        nif = input("NIF del cliente a eliminar: ").strip()
        if nif in clientes:
            del clientes[nif]
            print("Cliente eliminado.")
        else:
            print("No se encontró un cliente con ese NIF.")

    elif opcion == "3":
        nif = input("NIF del cliente a consultar: ").strip()
        if nif in clientes:
            print(f"\nDatos del cliente ({nif}):")
            for clave, valor in clientes[nif].items():
                print(f"  {clave.capitalize()}: {valor}")
        else:
            print("No se encontró un cliente con ese NIF.")

    elif opcion == "4":
        print("\n--- Todos los clientes ---")
        if not clientes:
            print("No hay clientes registrados.")
        for nif, datos in clientes.items():
            print(f"NIF: {nif} | Nombre: {datos['nombre']}")

    elif opcion == "5":
        print("\n--- Clientes preferentes ---")
        preferentes = {nif: datos for nif, datos in clientes.items() if datos["preferente"]}
        if not preferentes:
            print("No hay clientes preferentes.")
        for nif, datos in preferentes.items():
            print(f"NIF: {nif} | Nombre: {datos['nombre']}")

    elif opcion == "6":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")

#