from ejercicio8.ejercicio8_vehiculo import Vehiculo


class Terrestres(Vehiculo):
    def __init__(self, marca, modelo, capacidad_pasajeros, numero_ruedas):
        super().__init__(marca, modelo, capacidad_pasajeros)
        self.__numero_ruedas = numero_ruedas

    
    def get_numero_ruedas(self):
        return self.__numero_ruedas

   
    def set_numero_ruedas(self, numero_ruedas):
        self.__numero_ruedas = numero_ruedas

    def frenar(self):
        print(f"  {self.get_marca()} {self.get_modelo()} frenando con {self.__numero_ruedas} ruedas.")

    def mover(self):
        print(f"  {self.get_marca()} {self.get_modelo()} avanza por tierra con {self.__numero_ruedas} ruedas.")

    def __str__(self):
        return super().__str__() + f" | Ruedas: {self.__numero_ruedas}"