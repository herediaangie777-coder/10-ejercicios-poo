class Empleado:
    def __init__(self, id, nombre, salario):
        self.__id = id
        self.__nombre = nombre
        self.__salario = salario

    
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_salario(self):
        return self.__salario

    
    def set_id(self, id):
        self.__id = id

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_salario(self, salario):
        self.__salario = salario

    def calcular_salario(self):
        return self.__salario

    def __str__(self):
        return (f"[{self.__class__.__name__}] ID: {self.__id} | Nombre: {self.__nombre} | "
                f"Salario: ${self.calcular_salario():,.0f}")



