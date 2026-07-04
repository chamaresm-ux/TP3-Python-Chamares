#Contador de Instancias: Crear una clase `Contador` que lleve la cuenta de cuántos
#objetos se han creado con ella.

class Contador:
    def __init__(self, valor_inicial):
        self.__valor = valor_inicial

    def incrementar(self):
        self.__valor += 1

    def decrementar(self):
        self.__valor -= 1

    def get_valor(self):
        return self.__valor

    def __str__(self):
        return f"Valor del contador: {self.__valor}"


print("----- CARGA DEL CONTADOR -----")

valor_inicial = int(input("Ingrese el valor inicial del contador: "))

contador = Contador(valor_inicial)

print("\n----- CONTADOR ORIGINAL -----")
print(contador)

print("\n----- INCREMENTANDO EL CONTADOR -----")
contador.incrementar()
print(contador)

print("\n----- DECREMENTANDO EL CONTADOR -----")
contador.decrementar()
print(contador)


# Aclaración
# Si este contador se usara para controlar una lista de elementos,
# cada vez que se agregue un elemento se llama al método incrementar.
# Cada vez que se elimine un elemento se llama al método decrementar.
# Entonces el valor del contador se modifica según la cantidad de elementos.