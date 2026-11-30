#ejercicio 1
def emailUsuario(email):
    return "@" in email

correo = input("por favor ingrese una direccion email: ")

if emailUsuario(correo):
    print("la direccion es vañida.")
else:
    print("La direccion no es valida")

#ejercicio 2


def suma_numeros(numero):
    numero = abs(numero)
    suma = 0

    while numero > 0:
        suma += numero % 10
        numero //= 10

    return suma

num = int(input("Ingrese un numero, para terminar ingesar 0: "))

while num != 0:
    print(f"suma de tus numeros ingresados: ", suma_numeros(num))
    num = int(input("Ingrese otro numero, 0 si quieres finalizar: "))


#Ejercicio 3

def suma_numero(numero):
    numero = abs(numero)
    suma = 0

    while numero > 0:
        suma += numero % 10
        numero //= 10

    return suma

suma_numero1 = 0
suma_total_numero = 0

num = int(input("Ingrese un numero, para terminar ingesar 0"))

while num != 0:
    sn = suma_numero(num)

    print("suma de numeros: ", sn)

    suma_numero1 += num
    suma_total_numero += sn

    num = int(input("Ingrese otro numero, 0 si quieres finalizar: "))

print("sumatoria de numeros: ", suma_numero1)
print("Sumatoria de tus numeros Digitados: ", suma_total_numero)


#Ejercicio 4

def es_primito(nume):
    if nume < 2:
        return False
    for i in range(2, nume):
        if nume % i == 0:
            return False
    return True

num = int(input("Ingrese un número: "))

if es_primito(num):
    print("Es primo")
else:
    print("No es primo")

#Ejecicio 5

def frecuencia(numero, digito):
    return str(numero).count(str(digito))

num = input("Ingrese un número: ")
dig = input("Ingrese un dígito: ")

print("Cantidad de ocurrencias:", frecuencia(num, dig))

#Ejecicio 6

def factorial(n):
    fac = 1
    for i in range(1, n + 1):
        fac *= i
    return fac

cantidad = 0

num = int(input("Ingrese un número (0 para terminar): "))

while num != 0:
    print("Factorial:", factorial(num))
    cantidad += 1
    num = int(input("Ingrese otro número (0 para terminar): "))

print("Total de números leídos:", cantidad)

#Ejecicio 7

def suma_digitos(n):
    suma = 0
    for d in str(n):
        suma += int(d)
    return suma

mayor_num = 0
mayor_suma = 0
contador = 0

num = int(input("Ingrese un número positivo (0 para terminar): "))

while num != 0:
    suma = suma_digitos(num)

    if suma > mayor_suma:
        mayor_suma = suma
        mayor_num = num

    if suma < 10:
        contador += 1

    num = int(input("Ingrese otro número (0 para terminar): "))

print("Número con mayor suma de dígitos:", mayor_num)
print("Cantidad con suma menor que 10:", contador)

#Ejecicio 8

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def suma_digitos(n):
    suma = 0
    for d in str(n):
        suma += int(d)
    return suma

def frecuencia(n, d):
    return str(n).count(str(d))

def factorial(n):
    fac = 1
    for i in range(1, n + 1):
        fac *= i
    return fac

digito = input("Ingrese un dígito: ")

mayor = 0

num = int(input("Ingrese un número primo: "))

while es_primo(num):
    print("Suma de dígitos:", suma_digitos(num))
    print("Frecuencia del dígito:", frecuencia(num, digito))

    if num > mayor:
        mayor = num

    num = int(input("Ingrese otro número primo: "))

print("Factorial del mayor número ingresado:", factorial(mayor))

#Ejecicio 9

"""
En el valor de X se devolvera el numero 9, y en el valor de Y se devolvera el numero 10
"""

#Ejecicio 10

"""

"""