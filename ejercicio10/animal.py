class Animal:
    def __init__(self, nombre, edad, especie):
        self.__nombre = nombre
        self.__edad = edad
        self.__especie = especie


    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    def get_especie(self):
        return self.__especie


    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_edad(self, edad):
        self.__edad = edad

    def set_especie(self, especie):
        self.__especie = especie

    def hacer_sonido(self):
        print(f"  {self.__nombre} hace un sonido genérico.")

    def comer(self):
        print(f"  {self.__nombre} está comiendo.")

    def __str__(self):
        return f"[{self.__class__.__name__}] {self.__nombre} ({self.__especie}, {self.__edad} años)"