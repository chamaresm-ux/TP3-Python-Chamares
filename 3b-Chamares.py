#Clase Empleado: Crear una clase `Empleado` que herede de `Persona`, agregue `sueldo` y
#un método para calcular bonificaciones.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}"
        )


class Empleado(Persona):
    def __init__(self, nombre, edad, sueldo, porcentaje_bonificacion):
        super().__init__(nombre, edad)
        self.sueldo = sueldo
        self.porcentaje_bonificacion = porcentaje_bonificacion

    def calcular_bonificacion(self):
        return self.sueldo * self.porcentaje_bonificacion / 100

    def calcular_sueldo_final(self):
        return self.sueldo + self.calcular_bonificacion()

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}\n"
            f"Sueldo base: ${self.sueldo}\n"
            f"Porcentaje de bonificación: {self.porcentaje_bonificacion}%\n"
            f"Bonificación: ${self.calcular_bonificacion()}\n"
            f"Sueldo final: ${self.calcular_sueldo_final()}"
        )


print("----- CARGA DE EMPLEADO -----")

nombre = input("Ingrese el nombre del empleado: ")
edad = int(input("Ingrese la edad del empleado: "))
sueldo = float(input("Ingrese el sueldo base del empleado: "))

print("\nSi no desea asignar bonificación, ingrese 0.")
porcentaje_bonificacion = float(input("Ingrese el porcentaje de bonificación: "))

empleado = Empleado(nombre, edad, sueldo, porcentaje_bonificacion)

print("\n----- DATOS DEL EMPLEADO -----")
print(empleado)