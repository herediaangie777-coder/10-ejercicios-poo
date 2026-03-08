from animal import Animal


class Aves(Animal):
    def __init__(self, nombre, edad, especie, envergadura_alas):
        super().__init__(nombre, edad, especie)
        self.__envergadura_alas = envergadura_alas


    def get_envergadura_alas(self):
        return self.__envergadura_alas


    def set_envergadura_alas(self, envergadura_alas):
        self.__envergadura_alas = envergadura_alas

    def volar(self):
        print(f"  {self.get_nombre()} vuela con una envergadura de {self.__envergadura_alas}cm.")

    def hacer_sonido(self):
        print(f"  {self.get_nombre()} canta/pía.")

    def __str__(self):
        return super().__str__() + f" | Envergadura: {self.__envergadura_alas}cm"