class Cuidador:
    def __init__(self, nombre, anios_experiencia):
        self.__nombre = nombre
        self.__anios_experiencia = anios_experiencia


    def get_nombre(self):
        return self.__nombre

    def get_anios_experiencia(self):
        return self.__anios_experiencia


    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_anios_experiencia(self, anios_experiencia):
        self.__anios_experiencia = anios_experiencia

    def __str__(self):
        return f"Cuidador: {self.__nombre} ({self.__anios_experiencia} años exp.)"