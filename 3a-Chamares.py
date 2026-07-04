#Herencia con clase Estudiante: Crear una clase `Estudiante` que herede de `Persona` y
#agregue atributos como `curso` y `nota_final`.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}"
        )


class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}\n"
            f"Carrera: {self.carrera}"
        )


print("----- CARGA DE ESTUDIANTE -----")

nombre = input("Ingrese el nombre del estudiante: ")
edad = int(input("Ingrese la edad del estudiante: "))
carrera = input("Ingrese la carrera del estudiante: ")

estudiante = Estudiante(nombre, edad, carrera)

print("\n----- DATOS DEL ESTUDIANTE -----")
print(estudiante)