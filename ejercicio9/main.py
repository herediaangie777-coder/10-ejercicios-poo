from datetime import date

from cliente  import Cliente
from producto import Producto
from pedido  import Pedido


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 9: PEDIDOS (Composición)")


    pedido1 = Pedido(
        Cliente("Ana Gómez", "ana@email.com", "300-111-2233"),
        date(2024, 11, 15)
    )
    print("\n--- Armando pedido de Ana ---")
    pedido1.agregar_item(Producto("P001", "Laptop",   3_500_000))
    pedido1.agregar_item(Producto("P002", "Mouse",       80_000))
    pedido1.agregar_item(Producto("P003", "Teclado",    150_000))

   
    pedido2 = Pedido(
        Cliente("Luis Pérez", "luis@email.com", "311-444-5566"),
        date(2024, 11, 16)
    )
    print("\n--- Armando pedido de Luis ---")
    pedido2.agregar_item(Producto("P004", "Monitor",  1_200_000))
    pedido2.agregar_item(Producto("P005", "Audífonos",  250_000))
    pedido2.agregar_item(Producto("P002", "Mouse",       80_000))

    
    pedido1.mostrar_pedido()
    pedido2.mostrar_pedido()

    
    print("\n--- Resumen de pedidos ---")
    for pedido in [pedido1, pedido2]:
        print(f"  {pedido}")

if __name__ == "__main__":
    main()
