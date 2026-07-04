#Sistema de Gestión Escolar: Crear clases para representar alumnos, profesores, materias
#y notas. Diseñar métodos para registrar calificaciones y obtener promedios.

class Alumno:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def calcular_promedio(self):
        if len(self.notas) == 0:
            return 0

        return sum(self.notas) / len(self.notas)

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}\n"
            f"Notas: {self.notas}\n"
            f"Promedio: {self.calcular_promedio()}"
        )


class Curso:
    def __init__(self, nombre_curso):
        self.nombre_curso = nombre_curso
        self.alumnos = []

    def agregar_alumno(self, alumno):
        self.alumnos.append(alumno)

    def buscar_alumno(self, nombre):
        for alumno in self.alumnos:
            if alumno.nombre.lower() == nombre.lower():
                return alumno

        return None

    def eliminar_alumno(self, nombre):
        alumno = self.buscar_alumno(nombre)

        if alumno is not None:
            self.alumnos.remove(alumno)
            return f"El alumno '{nombre}' fue eliminado correctamente."
        else:
            return f"No se encontró el alumno '{nombre}'."

    def listar_alumnos(self):
        if len(self.alumnos) == 0:
            return "No hay alumnos cargados en el curso."

        listado = ""
        for alumno in self.alumnos:
            listado += f"{alumno}\n\n"

        return listado

    def __str__(self):
        return (
            f"Curso: {self.nombre_curso}\n\n"
            f"Alumnos cargados:\n"
            f"{self.listar_alumnos()}"
        )


print("----- CARGA DEL CURSO -----")

nombre_curso = input("Ingrese el nombre del curso: ")

curso = Curso(nombre_curso)

cantidad_alumnos = int(input("Ingrese la cantidad de alumnos que desea cargar: "))

for i in range(cantidad_alumnos):
    print(f"\n----- CARGA DEL ALUMNO {i + 1} -----")

    nombre = input("Ingrese el nombre del alumno: ")
    edad = int(input("Ingrese la edad del alumno: "))

    alumno = Alumno(nombre, edad)

    cantidad_notas = int(input("Ingrese la cantidad de notas del alumno: "))

    for j in range(cantidad_notas):
        nota = float(input(f"Ingrese la nota {j + 1} (si la nota es con decimal, ponerla con punto. Ej: 9.50): "))
        alumno.agregar_nota(nota)

    curso.agregar_alumno(alumno)


print("\n----- ALUMNOS CARGADOS -----")
print(curso.listar_alumnos())


print("----- BUSCAR ALUMNO -----")
nombre_buscar = input("Ingrese el nombre del alumno que desea buscar o ingrese 0 si no desea buscar ninguno: ")

if nombre_buscar == "0":
    print("No se buscó ningún alumno.")
else:
    alumno_encontrado = curso.buscar_alumno(nombre_buscar)

    if alumno_encontrado is not None:
        print("\nAlumno encontrado:")
        print(alumno_encontrado)
    else:
        print(f"No se encontró el alumno '{nombre_buscar}'.")


print("\n----- ELIMINAR ALUMNO -----")
nombre_eliminar = input("Ingrese el nombre del alumno que desea eliminar o ingrese 0 si no desea eliminar ninguno: ")

if nombre_eliminar == "0":
    print("No se eliminó ningún alumno.")
else:
    print(curso.eliminar_alumno(nombre_eliminar))


print("\n----- LISTA FINAL DE ALUMNOS -----")
print(curso.listar_alumnos())