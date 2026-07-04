#Sistema de Biblioteca: Implementar clases `Libro`, `Usuario` y `Biblioteca`. La biblioteca
#debe permitir prestar libros, devolver y listar préstamos activos.

class Libro:
    def __init__(self, titulo, autor, disponible):
        self.titulo = titulo
        self.autor = autor
        self.disponible = disponible

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return f"El libro '{self.titulo}' fue prestado correctamente."
        else:
            return f"El libro '{self.titulo}' no está disponible para prestar."

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            return f"El libro '{self.titulo}' fue devuelto correctamente."
        else:
            return f"El libro '{self.titulo}' ya se encontraba disponible."

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return (
            f"Título: {self.titulo}\n"
            f"Autor: {self.autor}\n"
            f"Estado: {estado}"
        )


class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def prestar_libro(self, titulo):
        libro = self.buscar_libro(titulo)

        if libro is not None:
            return libro.prestar()
        else:
            return f"No se encontró el libro '{titulo}'."

    def devolver_libro(self, titulo):
        libro = self.buscar_libro(titulo)

        if libro is not None:
            return libro.devolver()
        else:
            return f"No se encontró el libro '{titulo}'."

    def listar_libros(self):
        if len(self.libros) == 0:
            return "No hay libros cargados en la biblioteca."

        listado = ""
        for libro in self.libros:
            listado += f"{libro}\n\n"

        return listado

    def __str__(self):
        return (
            f"Biblioteca: {self.nombre}\n\n"
            f"Libros cargados:\n"
            f"{self.listar_libros()}"
        )


print("----- CARGA DE BIBLIOTECA -----")

nombre_biblioteca = input("Ingrese el nombre de la biblioteca: ")

biblioteca = Biblioteca(nombre_biblioteca)

cantidad = int(input("Ingrese la cantidad de libros que desea cargar: "))

for i in range(cantidad):
    print(f"\n----- CARGA DEL LIBRO {i + 1} -----")

    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor del libro: ")

    libro = Libro(titulo, autor, True)
    biblioteca.agregar_libro(libro)

print("\n----- LIBROS CARGADOS -----")
print(biblioteca.listar_libros())


print("----- PRÉSTAMO DE LIBRO -----")
titulo_prestar = input("Ingrese el título del libro que desea prestar o ingrese 0 si no desea prestar ninguno: ")

if titulo_prestar == "0":
    print("No se prestó ningún libro.")
else:
    print(biblioteca.prestar_libro(titulo_prestar))


print("\n----- DEVOLUCIÓN DE LIBRO -----")
titulo_devolver = input("Ingrese el título del libro que desea devolver o ingrese 0 si no desea devolver ninguno: ")

if titulo_devolver == "0":
    print("No se devolvió ningún libro.")
else:
    print(biblioteca.devolver_libro(titulo_devolver))


print("\n----- LISTA FINAL DE LIBROS -----")
print(biblioteca.listar_libros())