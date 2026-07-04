#Clase Persona: Crear una clase `Persona` con atributos `nombre`, `edad` y un método
#que imprima los datos.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Nombre: {self.nombre}\nEdad: {self.edad}"


print("----- CARGA DE PERSONA -----")

nombre = input("Ingrese el nombre de la persona: ")
edad = int(input("Ingrese la edad de la persona: "))

persona = Persona(nombre, edad)

print("\n----- DATOS DE LA PERSONA -----")
print(persona)