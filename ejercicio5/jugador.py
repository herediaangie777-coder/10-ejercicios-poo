class Jugador:
    def __init__(self, nombre, edad, posicion, numero_camiseta):
        self.__nombre = nombre
        self.__edad = edad
        self.__posicion = posicion
        self.__numero_camiseta = numero_camiseta

    
    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    def get_posicion(self):
        return self.__posicion

    def get_numero_camiseta(self):
        return self.__numero_camiseta

    
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_posicion(self, posicion):
        self.__posicion = posicion

    def set_numero_camiseta(self, numero_camiseta):
        self.__numero_camiseta = numero_camiseta

    def __str__(self):
        return (f"#{self.__numero_camiseta} {self.__nombre} "
                f"({self.__posicion}, {self.__edad} años)")