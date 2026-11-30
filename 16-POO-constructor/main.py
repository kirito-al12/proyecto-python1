from vehiculo import Vehiculo

carro = Vehiculo("Amarillo", "Renault", "Logan", 150, 200, 4)
carro2 = Vehiculo("Verde", "Seat", "Panda", 240, 180, 4)
carro3 = Vehiculo("Azul", "Citroën", "Xsara", 100, 180, 4)
carro4 = Vehiculo("Rojo", "Mercedes", "Clase A", 350, 400, 4)

print(carro.getInfo())
print("\n" + carro2.getInfo())
print("\n" + carro3.getInfo())
print("\n" + carro4.getInfo())

# Detectar tipado
print("\n--- Tipado ---")
if type(carro3) == Vehiculo:
    print("Es un objeto correcto")
else:
    print("No es un objeto correcto")

# Visibilidad
print("\n--- Visibilidad ---")
print(carro.soy_publico)
print(carro.getPrivado())