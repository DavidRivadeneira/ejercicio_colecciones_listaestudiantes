# Programa: Registro de estudiantes y notas

# creación del diccionario
estudiantes = {}

# agregar datos
estudiantes["Davis"] = 9.5
estudiantes["Juan"] = 9.0
estudiantes["Maria"] = 8.5
estudiantes["Ana"] = 7.0

# mostrar información almacenada
print("Lista de estudiantes y notas:")
for nombre, nota in estudiantes.items():
    print(nombre, ":", nota)

# buscar un estudiante
buscar = "Juan"
if buscar in estudiantes:
    print("\nLa nota de", buscar, "es:", estudiantes[buscar])

# eliminar un estudiante
del estudiantes["Davis"]

print("\nLista actualizada después de eliminar:")
for nombre, nota in estudiantes.items():
    print(nombre, ":", nota)