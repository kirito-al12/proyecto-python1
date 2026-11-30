"""
# funcion sin parametros o retorno de valores
def diHola():
    print("Hello!")

diHola()    #llamada a la funcion, 'Hello!' se muestra en la consola

# funcion con un parametro
def holaConNombre(name):
    print("Hello " + name + "!")

holaConNombre("Ada")    #llamada a la función, 'Hello Ada!' se muestra en consola

# función con múltiples parámetros con una sentecia de retorno
def multiplica(val1, val2):
    return val1 * val2

multiplica(3, 5)    #muestra 15 en la consola

def suma(a, b=3):
    return a + b

result = suma(1)
#result = 4

result = suma(b=2, a=2)
# resultado = 4

result = suma(3, b=2)
#result = 5
# resut2 = suma(b=2, 3)
#lanzará SyntaxError

s = suma
result =s(1, 2)
# result = 3


print(multiplica(3)) #TypeError: multiplica() utiliza exactamente 2 argumentos (0 proporcionan)

print(multiplica('a', 5)) #'aaaaa' mostrado en la consola

print(multiplica('a', 'b')) #TypeError: Python no puede multiplicar dos strings

def miFution():
    print('this will print')
    print('so will this')

x = 7
# la asignacion de c no es parte de la funcion ya que no esta intentada

def duplica(num):
    x = num * 2
    return x

print(x)    #error - x no esta definida
print(duplica(4))   #muestra 8
"""
"""
FUNCIONES:
Una funcion es un conjunto de instrucciones agrupadas bajo
 un nombre concreto que pueden reutilizarse invocando a
 la funcion cuantas veces como sea necesario. Ejemplo de sintaxis

 def nombreDeMiFuncion(parametros):
    #bleque de codigo / conjunto  de instrucciones 
#invocar
nombreDeMiFuncion(mi_parametro)
"""
#Ejemplo 1
print(" ####### Ejemplo 1 ######")
#definir funcion
def muestraNombre():
    print("Victor")
    print("Pedro")
    print("Juan")
    print("Felipe")
    print("Santiago")
    print("Sandra")
#invocar funcion
muestraNombre()

#Ejemplo 2 - Parametros

print(" ##### Ejemplo 2 PARAMETROS #####")

def mostarTuNombre(nombre): #parametro
    print(f"Tu nombre es: {nombre}")
nombre = input("Introduce tu nombre: ")
mostarTuNombre(nombre)

def mostarTuNombre(nombre, edad): #parametro
    print(f"Tu nombre es: {nombre}")
    if edad >= 18:
        print(f"Y eres mayor de edad")

nombre = input("Introduce tu nombre: ")
mostarTuNombre(nombre, 19)

#ejemplo 3 - Parametros
print(" ###### Ejemplo 3 PARAMETROS Tablas de Multiplicar ######")

def tabla(numero):
    print(f"Tabla de multiplicar del numero: {numero}")

    for contador in range(5):
        operacion = numero * contador
        print(f"{numero} x {contador} = {operacion}")

    print("\n") #salto de linea
tabla(3)
tabla(14)

#Ejemplo 4 - Parametros opcionales
print(" ###### Ejemplo 4 PARAMETROS Opcionales ######")
def getEmpleado (nombre, dni = None):
    print("EMPLEADO")
    print(f"Nombre: {nombre}")
    if dni != None:
        print(f"DNI: {dni}")

getEmpleado("Carlos Mulcue", 12345678)

#Ejemplo 5 - Parametros Opcionales y return o devolver datos de una funcion
print(" ###### Ejemplos 5 PARAMETROS Opcionales y return o devolver datos de una funcion ######")
def calculadora(numero1, numero2, basicas = False):
    suma = numero1 + numero2
    resta = numero1 - numero2
    multiplicacion = numero1 * numero2
    divicion = numero1 / numero2
    cadena = ""
    if basicas != False:
        cadena += "Suma: " + str(suma)
        cadena += "\n"
        cadena += "Resta: " + str(resta) 
        cadena += "\n"
    else:
        cadena += "Multiplicacion: " + str(multiplicacion)
        cadena += "\n"
        cadena += "Division: " + str(divicion)
        cadena += "\n"
    return cadena
print(calculadora(10, 5, True))

#Ejemplo 6 - Uso de funciones dentro de una funcion
print(" ####### Ejemplo 6 Funciones dentro de una funcion #####")

def getNombre(nombre):
    texto = f"El nombre es: {nombre}"
    return texto

def getApellidos(apellidos):
    texto = f"El apellido es: {apellidos}"
    return texto
def devuelveTodo(nombre, apellidos):
    texto = getNombre(nombre) + "\n" + getApellidos(apellidos)
    return texto
print(devuelveTodo("Jeffrey", "Mulcue"))

#Ejemplo 7 - Funcion Lambda
print(" ##### Ejemplo 7 Funcion Lambda #####")
dime_el_year = lambda year: f"El año es {year}"
print(dime_el_year(2026))