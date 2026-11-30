nombre = "ADSO SENA agrotic"

#Funciones Generales
print(type(nombre))

#Detectar el tipado
comprobar = isinstance(nombre, str)
if comprobar:
    print("Esa variable es String")
else:
    print("Esa variable NO es un String")
if not isinstance(nombre, float):
    print("Esa variable No es un numero con Decimales")

#Limpiar espacios de un String 
frase = "        mi contenido       "
print(frase)
print(frase.strip())

#Elominar variable
year = 2024
print(year)
del year
#print(year)

#comprobar variable vacia
texto = " fff "
if len(texto) <= 0 :
    print("La variable esta vacia")
else:
    print("La variable tiene contenido: ", len(texto))

#encontrar caracteres en un texto
frase = "La vida es bella"
print(frase.find("vida"))

#Reemplazar palablas de un string
nueva_frase = frase.replace("vida", "moto")
print(nueva_frase)

#Mayusculas y minusculas
print(frase)
print(frase.lower())
print(frase.upper())