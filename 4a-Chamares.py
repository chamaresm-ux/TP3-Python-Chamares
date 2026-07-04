#Clase Curso con lista de Estudiantes: Crear una clase `Curso` que contenga una lista de
#objetos `Estudiante`. Agregar métodos para añadir estudiantes y mostrar todos los
#datos.

class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Nombre: {self.nombre} - Edad: {self.edad}"


class Curso:
    def __init__(self, nombre_curso):
        self.nombre_curso = nombre_curso
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)

    def mostrar_estudiantes(self):
        if len(self.estudiantes) == 0:
            return "No hay estudiantes cargados en el curso."

        listado = ""
        for estudiante in self.estudiantes:
            listado += f"- {estudiante}\n"

        return listado

    def __str__(self):
        return (
            f"Curso: {self.nombre_curso}\n"
            f"Estudiantes cargados:\n"
            f"{self.mostrar_estudiantes()}"
        )


print("----- CARGA DE CURSO -----")

nombre_curso = input("Ingrese el nombre del curso: ")

curso = Curso(nombre_curso)

cantidad = int(input("Ingrese la cantidad de estudiantes que desea cargar: "))

for i in range(cantidad):
    print(f"\n----- CARGA DEL ESTUDIANTE {i + 1} -----")
    nombre = input("Ingrese el nombre del estudiante: ")
    edad = int(input("Ingrese la edad del estudiante: "))

    estudiante = Estudiante(nombre, edad)
    curso.agregar_estudiante(estudiante)

print("\n----- DATOS DEL CURSO -----")
print(curso)