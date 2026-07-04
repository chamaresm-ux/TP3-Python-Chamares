#Encapsulamiento: Implementar atributos privados para `nombre` y `edad` en la clase
#`Persona` y proporcionar métodos `get` y `set`.

class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_edad(self):
        return self.__edad

    def set_edad(self, edad):
        if edad >= 0:
            self.__edad = edad
        else:
            print("La edad no puede ser negativa.")

    def __str__(self):
        return (
            f"Nombre: {self.__nombre}\n"
            f"Edad: {self.__edad}"
        )


print("----- CARGA DE PERSONA -----")

nombre = input("Ingrese el nombre de la persona: ")
edad = int(input("Ingrese la edad de la persona: "))

persona = Persona(nombre, edad)

print("\n----- DATOS ORIGINALES -----")
print(persona)

print("\n----- MODIFICAR DATOS -----")

nuevo_nombre = input("Ingrese el nuevo nombre de la persona: ")
nueva_edad = int(input("Ingrese la nueva edad de la persona: "))

persona.set_nombre(nuevo_nombre)
persona.set_edad(nueva_edad)

print("\n----- DATOS MODIFICADOS -----")
print(persona)