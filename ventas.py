carrito = []

def mostrar_menu():
    print("\n=========================")
    print("    SISTEMA DE VENTAS    ")
    print("=========================")
    print("1. Agregar Producto")
    print("2. Ver Carrito")
    print("3. Calcular Total")
    print("4. Salir")
    print("=========================")

def agregar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    carrito.append({"nombre": nombre, "precio": precio})
    print(f"{nombre} agregado al carrito con exito!")

def ver_carrito():
    if not carrito:
        print("El carrito esta vacio.")
    else:
        print("\n--- PRODUCTOS EN EL CARRITO ---")
        for i, producto in enumerate(carrito, 1):
            print(f"{i}. {producto['nombre']} - S/. {producto['precio']}")

def calcular_total():
    if not carrito:
        print("El carrito esta vacio. El total es S/. 0.0")
    else:
        total = sum(producto['precio'] for producto in carrito)
        print(f"\n=========================")
        print(f" Total a pagar: S/. {total}")
        print(f"=========================")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            ver_carrito()
        elif opcion == "3":
            calcular_total()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida. Intente de nuevo.")

if __name__ == "__main__":
    main()