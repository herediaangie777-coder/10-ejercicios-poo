class Vehiculo:
    def __init__(self, marca, modelo, capacidad_pasajeros):
        self.__marca = marca
        self.__modelo = modelo
        self.__capacidad_pasajeros = capacidad_pasajeros

    
    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_capacidad_pasajeros(self):
        return self.__capacidad_pasajeros

    
    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_capacidad_pasajeros(self, capacidad_pasajeros):
        self.__capacidad_pasajeros = capacidad_pasajeros

    def mover(self):
        print(f"  {self.__class__.__name__} {self.__marca} {self.__modelo} está en movimiento.")

    def __str__(self):
        return (f"[{self.__class__.__name__}] {self.__marca} {self.__modelo} | "
                f"Pasajeros: {self.__capacidad_pasajeros}")






