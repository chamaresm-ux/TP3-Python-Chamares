#Clase Rectángulo: Crear una clase `Rectangulo` con atributos `base` y `altura`, y métodos
#para calcular área y perímetro.

class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

    def __str__(self):
        return (
            f"Base: {self.base}\n"
            f"Altura: {self.altura}\n"
            f"Área: {self.calcular_area()}\n"
            f"Perímetro: {self.calcular_perimetro()}"
        )


print("----- CARGA DEL RECTÁNGULO -----")

base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))

rectangulo = Rectangulo(base, altura)

print("\n----- DATOS DEL RECTÁNGULO CREADO -----")
print(rectangulo)