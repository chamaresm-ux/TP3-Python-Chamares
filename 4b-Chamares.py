#Tienda con Productos: Crear una clase `Tienda` que almacene productos, con métodos
#para agregar, eliminar y listar productos.

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return (
            f"Producto: {self.nombre}\n"
            f"Precio: ${self.precio}\n"
            f"Stock: {self.stock} unidades"
        )


class Tienda:
    def __init__(self, nombre_tienda):
        self.nombre_tienda = nombre_tienda
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def eliminar_producto(self, nombre_producto):
        for producto in self.productos:
            if producto.nombre.lower() == nombre_producto.lower():
                self.productos.remove(producto)
                return f"El producto '{nombre_producto}' fue eliminado correctamente."

        return f"No se encontró el producto '{nombre_producto}'."

    def listar_productos(self):
        if len(self.productos) == 0:
            return "No hay productos cargados en la tienda."

        listado = ""
        for producto in self.productos:
            listado += f"{producto}\n\n"

        return listado

    def __str__(self):
        return (
            f"Tienda: {self.nombre_tienda}\n\n"
            f"Productos cargados:\n"
            f"{self.listar_productos()}"
        )


print("----- CARGA DE TIENDA -----")

nombre_tienda = input("Ingrese el nombre de la tienda: ")

tienda = Tienda(nombre_tienda)

cantidad = int(input("Ingrese la cantidad de productos que desea cargar: "))

for i in range(cantidad):
    print(f"\n----- CARGA DEL PRODUCTO {i + 1} -----")

    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    stock = int(input("Ingrese el stock del producto: "))

    producto = Producto(nombre, precio, stock)
    tienda.agregar_producto(producto)

print("\n----- PRODUCTOS CARGADOS -----")
print(tienda.listar_productos())

print("----- ELIMINAR PRODUCTO -----")
nombre_eliminar = input("Ingrese el nombre del producto que desea eliminar o ingrese 0 si no desea eliminar ninguno: ")

if nombre_eliminar == "0":
    print("No se eliminó ningún producto.")
else:
    print(tienda.eliminar_producto(nombre_eliminar))

print("\n----- LISTA ACTUALIZADA DE PRODUCTOS -----")
print(tienda.listar_productos())

#ACA NO ENTENDI MUY BIEN EL TEMA DE ELIMINAR, 
#ASIQUE LO HICE DE LA FORMA QUE SE ME OCURRIO, PERO NO SE SI ESTA BIEN