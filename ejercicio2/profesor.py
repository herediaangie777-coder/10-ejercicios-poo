from usuario import Usuario

class Profesor(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, departamento):
        super().__init__(identificacion, nombre, apellido, correo)
        self.__departamento = departamento
        self.__limite_libros = 5

    def get_departamento(self):
        return self.__departamento

    def get_limite_libros(self):
        return self.__limite_libros

    def set_departamento(self, nuevo_departamento):
        if len(nuevo_departamento) > 0:
            self.__departamento = nuevo_departamento
        else:
            print("El departamento no puede estar vacio.")

    def prestar_libro(self, libro):
        if len(self.get_libros_prestados()) < self.__limite_libros:
            self._agregar_libro(libro)
            return f"Prof. {self.get_nombre()} ha prestado: {libro}"
        else:
            return f"Prof. {self.get_nombre()} ha alcanzado el limite de {self.__limite_libros} libros prestados."

    def __str__(self):
        libros = self.get_libros_prestados()
        libros_str = "\n     ".join(str(l) for l in libros) if libros else "Ninguno"
        return (
            f"Profesor : {self.get_nombre()} {self.get_apellido()}\n"
            f"  ID         : {self.get_identificacion()}\n"
            f"  Correo     : {self.get_correo()}\n"
            f"  Departamento: {self.__departamento}\n"
            f"  Libros     : {libros_str}"
        )