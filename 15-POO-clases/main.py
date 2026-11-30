# Programación Orientada a Objetos (POO - OOP)
# Definir una clase (molde para crear objetos del mismo tipo)
#(Vehiculo) con caracteristicas similares

class Vehiculo:
    # Atributos o propiedades (Variables)
    # Caracteristicas del vehiculo
    color = "Rojo"
    marca = "Ferrari"
    modelo = "Aventador"
    velocidad = 300
    caballaje = 500
    plazas = 2

    # Métodos, son acciones que hace el objeto (Vehiculo) -> (Funciones) 
    def acelerar(self):
        self.velocidad += 1

    def frenar(self):
        self.velocidad -= 1

    def getVelocidad(self):
        return self.velocidad

    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo

# Fin definición de clase

# crear objetos / Instanciar la clase
vehiculo = Vehiculo()

print("Vehículo 1:")
print(vehiculo.marca, vehiculo.color)
print("Velocidad actual:", vehiculo.getVelocidad())

vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.frenar()

print("Velocidad nueva:", vehiculo.getVelocidad())

vehiculo.setColor("Amarillo")
vehiculo.setModelo("Murciélago")
print(vehiculo.marca, vehiculo.getModelo(), vehiculo.getColor())

# Múltiples objetos
print("\n--- Vehículo 2 ---")
vehiculo2 = Vehiculo()
vehiculo2.setColor("Verde")
vehiculo2.setModelo("Gallardo")
print(vehiculo2.marca, vehiculo2.getModelo(), vehiculo2.getColor())