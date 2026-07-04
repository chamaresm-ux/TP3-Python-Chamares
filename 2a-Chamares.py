#Método `__str__`: Modificar las clases anteriores para que incluyan un método `__str__`
#que retorne una representación legible del objeto.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Edad: {self.edad}"
        )


print("----- CARGA DE PERSONA -----")

nombre = input("Ingrese el nombre de la persona: ")
edad = int(input("Ingrese la edad de la persona: "))

persona = Persona(nombre, edad)

print("\n----- OBJETO PERSONA MOSTRADO CON (str)-----")
print(persona)

#YA LO VENIA HACIENDO CON STRING, ASIQUE ESTE EJERCICIO NO CAMBIA MUCHO LOS ANTERIORES
