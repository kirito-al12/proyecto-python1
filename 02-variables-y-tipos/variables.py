""""
Una variable es un contenedor de información 
que dentro guardará un dato, se puede crear
muchas variables y cada una tenga un dato distinto 
"""


#Crear variables y asignarles un valor
texto = "SENA formacion en Python"
texto2 = "Carlos Mulcue"
numero = "17"
decimal = "3.14"

#Mostrar en pantalla el valor de las variables
print(texto)
print(texto2)
print(numero)
print(decimal)

print("-------------------------------------------------------------------------------------------------------------------")

#Sustituir el valor de algunas variables / reasignar un valor a una variable
numero = "23"
decimal = "3.1416"
print(numero)
print(decimal)

#concatenacion
nivel = "Aprendiz"
nombre = "ADSO"
centro = "Agropecuario"

print(nivel + " " + nombre + "-" + centro)
print("-------------------------------------------------------------------------------------------------------------------" )
print(f"{nivel} {nombre} - {centro}")
print("-------------------------------------------------------------------------------------------------------------------")
print("hola soy {} y mi centro es: {}".format(texto2, centro))