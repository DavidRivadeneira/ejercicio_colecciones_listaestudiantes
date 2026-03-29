# Tarea práctica: Colecciones de datos en Python

Este proyecto fue desarrollado como parte de la tarea práctica sobre **colecciones de datos: listas, conjuntos y diccionarios**.

## Objetivo
Aplicar el uso de colecciones de datos mediante el desarrollo de un programa sencillo que permita almacenar, organizar y mostrar información utilizando estructuras de datos.

## Descripción del programa
El programa está desarrollado en **Python** y utiliza un **diccionario** para registrar nombres de estudiantes junto con sus respectivas notas.

En el programa se realizan las siguientes operaciones:

- creación de la colección
- agregar datos
- mostrar información almacenada
- buscar un estudiante
- eliminar un registro
- recorrer los elementos restantes

## Estudiantes registrados
Los estudiantes ingresados en el programa son:

- Davis → 9.5
- Juan → 9.0
- Maria → 8.5
- Ana → 7.0

Posteriormente se busca la nota del estudiante **Juan** y se elimina al estudiante **Davis**.

## Código principal
```python
# creación del diccionario
estudiantes = {}

# agregar datos
estudiantes["Davis"] = 9.5
estudiantes["Juan"] = 9.0
estudiantes["Maria"] = 8.5
estudiantes["Ana"] = 7.0

# mostrar información
for nombre, nota in estudiantes.items():
    print(nombre, ":", nota)
