"""
#Estructura de control que me permite controlar el flujo del programa 
Condicional IF

SI se_cimple_esta_condicion
    Ejecutar grupo de instrucciones
SI NO:
    Ejecutar otro grupo de instrucciones

en python

if condicion:
    instrucciones
else:
    otras instrucciones
"""
# Ejemplo 1

print("################## Ejemplo 1 #################")

#color = "rojo"
#operador de comparacion ==
color = input("adivina cual es mi color favorito: ")
if color == "azul":
    print("El color es azul")
else:
    print("El color es Incorrecto")

print("################## Ejemplo 2 #################")

year = int(input("¿En que año estamos? "))   #variable que me compare el año

if year >= 2025:
    print("Estamos en el año 2026 o posterior")
else:
    print("Estamos en un año anterior a 2026")

print("################## Ejemplo 3 #################")

nombre = "Carlos Mulcue"
ciudad = "Popayan"
continente = "America del Sur"
edad = 17
mayoria_edad = 18

if edad >= mayoria_edad:
    #instrucciones

    print(f"{nombre} es mayor de edad!!")
    if continente != "america del sur":
        print(f"El usuario no es de {continente}")
    else:
        print(f"es americano y de {ciudad}")
else:
    print(f"{nombre} es menor de edad!!")

print("\n################## Ejemplo 4 #################")

dia = int(input("Introduce el dia de la semana (1-7): "))
"""if dia == 1:
    print("Es Lunes")
else:
    if dia == 2:
        print("Es Martes")
    else:
        if dia == 3:
            print("Es Miercoles")
        else:
            if dia == 4:
                print("Es Jueves")
            else:
                if dia == 5:
                    print("Es Viernes")
                else:
                    if dia == 6:
                        print("Es Sabado")
                    else:
                        if dia == 7:
                            print("Es Domingo")
"""

if dia == 1:
    print("Es Lunes")
elif dia == 2:
    print("Es Martes")
elif dia == 3:
    print("Es Miercoles")
elif dia == 4:
    print("Es Jueves")
elif dia == 5:
    print("Es Viernes")
elif dia == 6:
    print("Es Sabado")
elif dia == 7:
    print("Es Domingo")


print("\n################## Ejemplo 5 #################")                   

edad_minima = 18
edad_maxima = 65
edad_oficial = int(input("¿Tienes edad para trabajar? Digite su edad!! "))

if edad_oficial >= 18 and edad_oficial <= 65:
        print("Tienes edad para trabajar!!")
else: 
        print("No tienes edad para trabajar!!")

print("\n################## Ejemplo 6 #################")

pais = "Alemania"

if pais == "Mexico" or pais == "España" or pais == "Colombia":
    print(f"{pais} es un pais de habla hispana")
else: 
    print(f"{pais} no es un pais de habla hispana")


print("\n################## Ejemplo 7 #################")

pais = "Colombia"

if pais == "Mexico" or pais == "España" or pais == "Colombia":
    print(f"{pais} es un pais de habla hispana")
else: 
    print(f"{pais} no es un pais de habla hispana")

print("\n################## Ejemplo 8 #################")

pais = "España"

if pais != "Mexico" and pais != "España" and pais != "Colombia":
    print(f"{pais} no es un pais de habla hispana")
else:
    print(f"{pais} es un pais de habla hispana")