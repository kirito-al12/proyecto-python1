"""
Modulos: son funcionalidades ya hechas oara reutilizar

En  python hay muchos modulos, los podemos consultar aqui:


Podemos consegir modulos que ya vienen en el leguaje, 
modulos en internet, y tambien podemos crear modulos.

# Importar modulo propio
#from mimodulo import holaMundo
# frim mimodulo
# print(mimodulo.holaMundo("Carlos ADSO"))
# print(mimodulo.suma)

#print(holaMundo("Carlos ADSO"))

# Modulo fecha

import datetime

print(datetime.date.today())

fecha_completa = datetime.datetime.now()

print(fecha_completa)
print(fecha_completa.year)
print(fecha_completa.month)
print(fecha_completa.day)

fecha_personalizada = fecha_completa.strftime("%d/%m/%Y, %H:%M:%S")
print("Mi fecha perzonalizada es: ", fecha_personalizada)

print(datetime.datetime.now().timestamp())

import math

print("Raiz cuadrado de 10: ", math.sqrt(10))

print("Numero pi: ", math.pi)

print("Redondear: ", math.floor(6.854875))
"""

#Modulo ramdom

import random

print("Número aleatorio entre 15 y 67:", random.randint(15, 67))
