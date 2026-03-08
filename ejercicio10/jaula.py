from animal   import Animal
from cuidador import Cuidador


class Jaula:
    def __init__(self, numero, capacidad, cuidador: Cuidador):
        self.__numero = numero
        self.__capacidad = capacidad
        self.__cuidador = cuidador 
        self.__animales = []


    def get_numero(self):
        return self.__numero

    def get_capacidad(self):
        return self.__capacidad

    def get_cuidador(self):
        return self.__cuidador

    def get_animales(self):
        return self.__animales


    def set_numero(self, numero):
        self.__numero = numero

    def set_capacidad(self, capacidad):
        self.__capacidad = capacidad

    def set_cuidador(self, cuidador):
        self.__cuidador = cuidador

    def agregar_animal(self, animal: Animal):
        if len(self.__animales) < self.__capacidad:
            self.__animales.append(animal)
            print(f"  {animal.get_nombre()} asignado a jaula #{self.__numero}.")
        else:
            print(f"  Jaula #{self.__numero} está llena (capacidad: {self.__capacidad}).")

    def mostrar_info(self):
        print(f"\n  === Jaula #{self.__numero} | {self.__cuidador} ===")
        if not self.__animales:
            print("  Sin animales asignados.")
        for a in self.__animales:
            print(f"  {a}")

    def __str__(self):
        return (f"Jaula #{self.__numero} | Capacidad: {self.__capacidad} | "
                f"Animales: {len(self.__animales)} | {self.__cuidador}")