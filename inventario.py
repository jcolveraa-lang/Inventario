import os

class menu:
    def __init__(self):
        self.archivo = "inventario.txt"
        self.productos = {}
        self.cargar()

    def cargar(self):
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, "r") as f:
                    for linea in f:
                        nombre, cantidad = linea.strip().split(",")
                        self.productos[nombre] = int(cantidad)
            except Exception:
                print("Error al cargar el archivo.")

    def guardar(self):
        try:
            with open(self.archivo, "w") as f:
                for nombre, cantidad in self.productos.items():
                    f.write(f"{nombre},{cantidad}\n")
        except PermissionError:
            print("No se tienen permisos para guardar el archivo.")

    def agregar(self, nombre, cantidad):
        self.productos[nombre] = cantidad
        self.guardar()
        print("Producto agregado correctamente.")

    def eliminar(self, nombre):
        if nombre in self.productos:
            del self.productos[nombre]
            self.guardar()
            print("Producto eliminado correctamente.")
        else:
            print("El producto no existe.")

    def mostrar(self):
        if not self.productos:
            print("Inventario vacío.")
        else:
            print("\nInventario actual:")
            for nombre, cantidad in self.productos.items():
                print(f"{nombre}: {cantidad}")


def menu():
    inventario = Inventario()

    while True:
        print("\n--- MENÚ INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Eliminar producto")
        print("3. Mostrar productos")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            try:
                cantidad = int(input("Cantidad: "))
                inventario.agregar(nombre, cantidad)
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "2":
            nombre = input("Nombre del producto a eliminar: ")
            inventario.eliminar(nombre)

        elif opcion == "3":
            inventario.mostrar()

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida.")

if __name__ == "_main_":

    menu()