carrito = []

def mostrar_menu():
    print("\n--- SISTEMA DE VENTAS ---")
    print("1. Agregar Producto")
    print("2. Ver Carrito")
    print("3. Calcular Total")
    print("4. Salir")

def agregar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    carrito.append({"nombre": nombre, "precio": precio})
    print(f"{nombre} agregado al carrito")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
        if opcion == "1":
            agregar_producto()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida por el momento.")

if __name__ == "__main__":
    main()