import clases

print("------------ ----")
persona = clases.Persona()
persona.setNombre("Carlos")
persona.setApellidos("Pérez")
persona.setAltura("180 cm")
persona.setEdad("40 años")

print(f"La persona es: {persona.getNombre()} {persona.getApellidos()}")
print(persona.hablar())

print("\n---------------------")
informatico = clases.Informatico()
informatico.setNombre("Juan")
informatico.setApellidos("García")

print(f"El informático es: {informatico.getNombre()} {informatico.getApellidos()}")
print("Lenguajes:", informatico.getLenguajes())
print("Experiencia:", informatico.experiencia)
print(informatico.caminar())

print("\n------------------")
tecnico = clases.TecnicoRedes()
tecnico.setNombre("Raúl")
print(tecnico.auditarRedes, tecnico.getNombre())
print("Lenguajes heredados vía super():", tecnico.getLenguajes())