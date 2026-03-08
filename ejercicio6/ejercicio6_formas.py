import math


class FormaGeometrica:
    def __init__(self, color):
        self.__color = color

    
    def get_color(self):
        return self.__color

    
    def set_color(self, color):
        self.__color = color

    def calcular_area(self):
        raise NotImplementedError("Subclases deben implementar calcular_area()")

    def mostrar_informacion(self):
        print(f"  Forma: {self.__class__.__name__} | Color: {self.__color} | "
              f"Área: {self.calcular_area():.2f}")

    def __str__(self):
        return f"{self.__class__.__name__}(color={self.__color})"





