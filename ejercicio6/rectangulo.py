from ejercicio6.ejercicio6_formas import FormaGeometrica


class Rectangulo(FormaGeometrica):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.__base = base
        self.__altura = altura

    
    def get_base(self):
        return self.__base

    def get_altura(self):
        return self.__altura

    
    def set_base(self, base):
        self.__base = base

    def set_altura(self, altura):
        self.__altura = altura

    def calcular_area(self):
        return self.__base * self.__altura

    def __str__(self):
        return (f"Rectángulo(color={self.get_color()}, "
                f"base={self.__base}, altura={self.__altura})")