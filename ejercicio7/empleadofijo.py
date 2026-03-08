from ejercicio7.ejercicio7_empleado import Empleado


class EmpleadoFijo(Empleado):
    def __init__(self, id, nombre, salario, salario_fijo):
        super().__init__(id, nombre, salario)
        self.__salario_fijo = salario_fijo

    
    def get_salario_fijo(self):
        return self.__salario_fijo

    
    def set_salario_fijo(self, salario_fijo):
        self.__salario_fijo = salario_fijo

    def calcular_salario(self):
        return self.__salario_fijo