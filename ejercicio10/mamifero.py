from animal import Animal


class Mamifero(Animal):
    def __init__(self, nombre, edad, especie, tipo_pelaje):
        super().__init__(nombre, edad, especie)
        self.__tipo_pelaje = tipo_pelaje

  
    def get_tipo_pelaje(self):
        return self.__tipo_pelaje

    def set_tipo_pelaje(self, tipo_pelaje):
        self.__tipo_pelaje = tipo_pelaje

    def amamantar(self):
        print(f"  {self.get_nombre()} amamanta a sus crías.")

    def hacer_sonido(self):
        print(f"  {self.get_nombre()} ruge/gruñe.")

    def __str__(self):
        return super().__str__() + f" | Pelaje: {self.__tipo_pelaje}"