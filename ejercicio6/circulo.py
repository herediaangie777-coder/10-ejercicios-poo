import math

from ejercicio6.ejercicio6_formas import FormaGeometrica


class Circulo(FormaGeometrica):
    PI = math.pi

    def __init__(self, color, radio):
        super().__init__(color)
        self.__radio = radio

   
    def get_pi(self):
        return self.PI

    def get_radio(self):
        return self.__radio

    
    def set_radio(self, radio):
        self.__radio = radio

    def calcular_area(self):
        return self.PI * self.__radio ** 2

    def __str__(self):
        return f"Círculo(color={self.get_color()}, radio={self.__radio})"