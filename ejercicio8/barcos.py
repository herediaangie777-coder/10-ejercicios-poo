from ejercicio8.ejercicio8_vehiculo import Vehiculo


class Barcos(Vehiculo):
    def __init__(self, marca, modelo, capacidad_pasajeros, tipo_propulsion):
        super().__init__(marca, modelo, capacidad_pasajeros)
        self.__tipo_propulsion = tipo_propulsion

   
    def get_tipo_propulsion(self):
        return self.__tipo_propulsion

    
    def set_tipo_propulsion(self, tipo_propulsion):
        self.__tipo_propulsion = tipo_propulsion

    def anclar(self):
        print(f"  {self.get_marca()} {self.get_modelo()} está anclado.")

    def mover(self):
        print(f"  {self.get_marca()} {self.get_modelo()} navega con propulsión {self.__tipo_propulsion}.")

    def __str__(self):
        return super().__str__() + f" | Propulsión: {self.__tipo_propulsion}"