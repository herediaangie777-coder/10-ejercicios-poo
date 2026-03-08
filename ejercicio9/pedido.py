from datetime import date

from cliente  import Cliente
from producto import Producto


class Pedido:
    def __init__(self, cliente: Cliente, fecha: date):
        self.__cliente = cliente
        self.__fecha = fecha
        self.__items = []
        self.__total = 0

    
    def get_cliente(self):
        return self.__cliente

    def get_fecha(self):
        return self.__fecha

    def get_items(self):
        return self.__items

    def get_total(self):
        return self.__total

    
    def set_cliente(self, cliente):
        self.__cliente = cliente

    def set_fecha(self, fecha):
        self.__fecha = fecha

    def agregar_item(self, producto: Producto):
        self.__items.append(producto)
        self.__total += producto.get_precio()
        print(f"  Producto '{producto.get_nombre()}' agregado al pedido.")

    def mostrar_pedido(self):
        print(f"\n  === Pedido de {self.__cliente.get_nombre()} ({self.__fecha}) ===")
        for p in self.__items:
            print(f"  - {p}")
        print(f"  TOTAL: ${self.__total:,.0f}")

    def __str__(self):
        return (f"Pedido | Cliente: {self.__cliente.get_nombre()} | "
                f"Fecha: {self.__fecha} | Items: {len(self.__items)} | Total: ${self.__total:,.0f}")