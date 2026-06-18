def mostrar_menu():
    print("\n--- SISTEMA DE VENTAS ---")
    print("1. Agregar Producto")
    print("2. Ver Carrito")
    print("3. Calcular Total")
    print("4. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
        if opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida por el momento.")

if __name__ == "__main__":
    main()