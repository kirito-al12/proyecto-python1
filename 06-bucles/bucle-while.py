"""
#BUCLE WHILE
estructura de control que itera o repite la ejercion de una
 serie de instrucciones tantas veces como sea necesario, hasta
 que deje de cumplirse la condición

contador
while condicion:
    bloque de instrucciones
    actualizacion de contador
"""
contador = 1
while contador <= 100:
    print(f"Estoy en el numero: {contador}")
    contador += 1

    print("--------------------------------------")
    contador = 1
    muestrame = str(0)
    while contador <= 100:
        muestrame = muestrame + ", " + str(contador)
        contador +=1
        print(muestrame)

#Ejemplo

print("### EJEMPLO ###")

numero_usuario = int(input("¿De que numero quieres la tabla?: ")) #creacion de variable con parseo int
if numero_usuario < 1: #comprobar si el numero del usuario es menor a 1
    numero_usuario = 1 #le damos un valor de usuario que sera 1
print(f"### Tabla del {numero_usuario} ###") #se muestra la tabla de multiplicar
contador = 1 #se define el contador
while contador <= 10: #mientras que el contador sea menor o igual a 10 sigue entrando el bucle
    print(f"{numero_usuario} x {contador} = {numero_usuario*contador}")
    contador += 1 #Actualizamos el contador para uno de factores
else: # sino
    print("Tabla terminada.") #Termina