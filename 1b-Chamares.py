#Clase Círculo: Crear una clase `Circulo` que reciba el radio como atributo y tenga
#métodos para calcular el área y el perímetro.

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.14 * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * 3.14 * self.radio

    def __str__(self):
        return (
            f"Radio: {self.radio}\n"
            f"Área: {self.calcular_area()}\n"
            f"Perímetro: {self.calcular_perimetro()}"
        )


print("----- CARGA DEL CÍRCULO -----")

radio = float(input("Ingrese el radio del círculo: "))

circulo = Circulo(radio)

print("\n----- DATOS DEL CÍRCULO CREADO -----")
print(circulo)