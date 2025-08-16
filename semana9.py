# Archivo único: semana9.py

import time


class Producto:
    """
    Representa un producto individual en el inventario.

    Atributos:
        _producto_id (str): Identificador único del producto.
        _nombre (str): Nombre del producto.
        _cantidad (int): Cantidad disponible del producto.
        _precio (float): Precio del producto.
    """

    def __init__(self, producto_id, nombre, cantidad, precio):
        """
        Constructor para inicializar un nuevo objeto Producto.

        Args:
            producto_id (str): ID único del producto.
            Nombre (str): Nombre del producto.
            Cantidad (int): Cantidad inicial en stock.
            Precio (float): Precio unitario.
        """
        self._producto_id = producto_id
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    @property
    def producto_id(self):
        return self._producto_id

    @property
    def nombre(self):
        return self._nombre

    @property
    def cantidad(self):
        return self._cantidad

    @property
    def precio(self):
        return self._precio

    @cantidad.setter
    def cantidad(self, nueva_cantidad):
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self._cantidad = nueva_cantidad

    @precio.setter
    def precio(self, nuevo_precio):
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self._precio = nuevo_precio

    def __str__(self):
        return (f"ID: {self._producto_id}, Nombre: {self._nombre}, "
                f"Cantidad: {self._cantidad}, Precio: ${self._precio:.2f}")


class Inventario:
    """
    Gestiona la colección de productos en el inventario.
    """

    def __init__(self):
        # clave: producto_id (str), valor: Producto
        self._productos = {}

    def \
anadir_producto(self, producto_id, nombre, cantidad, precio):
        """
        Añade un nuevo producto al inventario.
        """
        if producto_id in self._productos:
            print(f"Error: El producto con ID '{producto_id}' ya existe.")
            return False

        try:
            cantidad = int(cantidad)
            precio = float(precio)
        except ValueError:
            print("Error: La cantidad debe ser un entero y el precio un número decimal.")
            return False

        if cantidad < 0 or precio < 0:
            print("Error: La cantidad y el precio deben ser no negativos.")
            return False

        nuevo_producto = Producto(producto_id, nombre, cantidad, precio)
        self._productos[producto_id] = nuevo_producto
        print(f"Producto '{nombre}' añadido correctamente.")
        return True

    def eliminar_producto(self, producto_id):
        """
        Elimina un producto del inventario por su ID.
        """
        if producto_id in self._productos:
            del self._productos[producto_id]
            print(f"Producto con ID '{producto_id}' eliminado correctamente.")
            return True
        else:
            print(f"Error: No se encontró ningún producto con ID '{producto_id}'.")
            return False

    def actualizar_producto(self, producto_id, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza la cantidad o el precio de un producto existente.
        """
        if producto_id in self._productos:
            producto = self._productos[producto_id]
            if nueva_cantidad is not None:
                if not isinstance(nueva_cantidad, int):
                    raise ValueError("La nueva cantidad debe ser un entero.")
                producto.cantidad = nueva_cantidad
            if nuevo_precio is not None:
                if not isinstance(nuevo_precio, (int, float)):
                    raise ValueError("El nuevo precio debe ser numérico.")
                producto.precio = float(nuevo_precio)
            print(f"Producto '{producto.nombre}' actualizado correctamente.")
            return True
        else:
            print(f"Error: No se encontró ningún producto con ID '{producto_id}'.")
            return False

    def buscar_producto_por_nombre(self, nombre):
        """
        Busca productos cuyo nombre contiene una cadena dada (búsqueda parcial).
        """
        resultados = []
        patron = (nombre or "").lower()
        for producto in self._productos.values():
            if patron in producto.nombre.lower():
                resultados.append(producto)
        return resultados

    def mostrar_productos(self):
        """
        Imprime una lista de todos los productos en el inventario.
        """
        if not self._productos:
            print("El inventario está vacío.")
        else:
            print("\n--- Inventario Actual ---")
            for producto in self._productos.values():
                print(producto)
            print("-------------------------")


def mostrar_menu():
    """
    Muestra el menú de opciones en la consola para el usuario.
    """
    print("\n--- Sistema de Gestión de Inventarios ---")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar todos los productos")
    print("6. Salir")
    print("-----------------------------------------")


def cargar_datos_ejemplo(inventario):
    """
    Función que carga productos de ejemplo en el inventario al inicio.
    """
    print("Cargando datos de ejemplo...")
    inventario.anadir_producto("101", "Lápices", 50, 2.50)
    inventario.anadir_producto("102", "Cuadernos A5", 75, 5.75)
    inventario.anadir_producto("103", "Bolígrafos", 120, 1.80)
    inventario.anadir_producto("104", "Gomas de Borrar", 90, 1.00)
    print("Datos de ejemplo cargados.")
    time.sleep(1)


def main():
    """
    Función principal que ejecuta la lógica del programa y maneja la interfaz de usuario.
    """
    inventario = Inventario()
    cargar_datos_ejemplo(inventario)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            print("\n--- Añadir Nuevo Producto ---")
            producto_id = input("Ingrese el ID del producto: ").strip()
            nombre = input("Ingrese el nombre: ").strip()
            try:
                cantidad = int(input("Ingrese la cantidad: ").strip())
                precio = float(input("Ingrese el precio: ").strip())
                inventario.anadir_producto(producto_id, nombre, cantidad, precio)
            except ValueError:
                print("Error: La cantidad debe ser un número entero y el precio un número decimal.")

        elif opcion == '2':
            print("\n--- Eliminar Producto ---")
            producto_id = input("Ingrese el ID del producto a eliminar: ").strip()
            inventario.eliminar_producto(producto_id)

        elif opcion == '3':
            print("\n--- Actualizar Producto ---")
            producto_id = input("Ingrese el ID del producto a actualizar: ").strip()
            print("¿Qué desea actualizar? (cantidad, precio, ambos o nada)")
            opcion_actualizar = input(
                "Ingrese 'c' para cantidad, 'p' para precio, 'a' para ambos, o 'n' para cancelar: "
            ).lower().strip()

            try:
                nueva_cantidad = None
                nuevo_precio = None

                if opcion_actualizar in ('c', 'a'):
                    nueva_cantidad = int(input("Ingrese la nueva cantidad: ").strip())
                if opcion_actualizar in ('p', 'a'):
                    nuevo_precio = float(input("Ingrese el nuevo precio: ").strip())

                if nueva_cantidad is not None or nuevo_precio is not None:
                    inventario.actualizar_producto(producto_id, nueva_cantidad, nuevo_precio)
                else:
                    print("Actualización cancelada.")
            except ValueError:
                print("Error: Ingrese valores numéricos válidos.")

        elif opcion == '4':
            print("\n--- Buscar Producto ---")
            nombre_busqueda = input("Ingrese el nombre o parte del nombre a buscar: ").strip()
            resultados = inventario.buscar_producto_por_nombre(nombre_busqueda)

            if resultados:
                print("\n--- Resultados de la búsqueda ---")
                for producto in resultados:
                    print(producto)
            else:
                print("No se encontraron productos con ese nombre.")

        elif opcion == '5':
            inventario.mostrar_productos()

        elif opcion == '6':
            print("Saliendo del sistema...")
            time.sleep(1)
            break

        else:
            print("Opción no válida. Por favor, intente de nuevo.")


if __name__ == "__main__":
    main()
