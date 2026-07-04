#Instanciación: Crear al menos tres objetos de la clase `Persona` e imprimir sus datos con
#el método correspondiente.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Nombre: {self.nombre}\nEdad: {self.edad}"


print("----- CARGA DE PERSONAS -----")

nombre1 = input("Ingrese el nombre de la primera persona: ")
edad1 = int(input("Ingrese la edad de la primera persona: "))

nombre2 = input("\nIngrese el nombre de la segunda persona: ")
edad2 = int(input("Ingrese la edad de la segunda persona: "))

nombre3 = input("\nIngrese el nombre de la tercera persona: ")
edad3 = int(input("Ingrese la edad de la tercera persona: "))

persona1 = Persona(nombre1, edad1)
persona2 = Persona(nombre2, edad2)
persona3 = Persona(nombre3, edad3)

print("\n----- PERSONAS CREADAS -----")

print("\nPRIMERA PERSONA")
print(persona1)

print("\nSEGUNDA PERSONA")
print(persona2)

print("\nTERCER PERSONA")
print(persona3)