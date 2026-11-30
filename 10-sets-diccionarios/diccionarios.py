# Diccionario: estructura clave -> valor
persona = {
    "nombre": "Carlos",
    "apellidos": "Paz",
    "correo": "carlos@gmail.com"
}

print(persona)
print(type(persona))
print("Correo:", persona["correo"])

# Lista de diccionarios
contactos = [
    {
        "nombre": "Juan",
        "email": "juan@gmail.com"
    },
    {
        "nombre": "Carlos",
        "email": "carlos@gmail.com"
    },
    {
        "nombre": "Pedro",
        "email": "pedro@gmail.com"
    }
]

contactos[0]["nombre"] = "Juancito"

print("\nListado de contactos:")
for contacto in contactos:
    print("Nombre del contacto:", contacto["nombre"])
    print("Email del contacto:", contacto["email"])
    print("----------------------------")