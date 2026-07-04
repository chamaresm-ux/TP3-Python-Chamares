#Jerarquía de Vehículos: Crear una clase base `Vehiculo` y derivar las clases `Auto` y
#`Moto`. Cada una debe tener métodos distintos.

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_datos_basicos(self):
        return (
            f"Marca: {self.marca}\n"
            f"Modelo: {self.modelo}"
        )

    def __str__(self):
        return self.mostrar_datos_basicos()


class Auto(Vehiculo):
    def __init__(self, marca, modelo, cantidad_puertas):
        super().__init__(marca, modelo)
        self.cantidad_puertas = cantidad_puertas

    def abrir_baul(self):
        return "Se abrió el baúl del auto."

    def __str__(self):
        return (
            f"Marca: {self.marca}\n"
            f"Modelo: {self.modelo}\n"
            f"Cantidad de puertas: {self.cantidad_puertas}"
        )


class Moto(Vehiculo):
    def __init__(self, marca, modelo, cilindrada):
        super().__init__(marca, modelo)
        self.cilindrada = cilindrada

    def hacer_willy(self):
        return "La moto está haciendo willy."

    def __str__(self):
        return (
            f"Marca: {self.marca}\n"
            f"Modelo: {self.modelo}\n"
            f"Cilindrada: {self.cilindrada} cc"
        )


print("----- CARGA DE AUTO -----")

marca_auto = input("Ingrese la marca del auto: ")
modelo_auto = input("Ingrese el modelo del auto: ")
cantidad_puertas = int(input("Ingrese la cantidad de puertas del auto: "))

auto = Auto(marca_auto, modelo_auto, cantidad_puertas)


print("\n----- CARGA DE MOTO -----")

marca_moto = input("Ingrese la marca de la moto: ")
modelo_moto = input("Ingrese el modelo de la moto: ")
cilindrada = int(input("Ingrese la cilindrada de la moto: "))

moto = Moto(marca_moto, modelo_moto, cilindrada)


print("\n----- VEHÍCULOS CARGADOS -----")

print("\nAUTO")
print(auto)
print(auto.abrir_baul())

print("\nMOTO")
print(moto)
print(moto.hacer_willy())