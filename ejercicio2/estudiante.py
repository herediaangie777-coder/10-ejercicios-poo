from usuario import Usuario

class Estudiante(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, carrera):
        super().__init__(identificacion, nombre, apellido, correo)
        self.__carrera = carrera
        self.__limite_libros = 3

   
    def get_carrera(self):
        return self.__carrera

    def get_limite_libros(self):
        return self.__limite_libros

    
    def set_carrera(self, nueva_carrera):
        if len(nueva_carrera) > 0:
            self.__carrera = nueva_carrera
        else:
            print("La carrera no puede estar vacía.")

   
    def prestar_libro(self, libro):
        if len(self.get_libros_prestados()) < self.__limite_libros:
            self._agregar_libro(libro)
            return f" {self.get_nombre()} ha prestado: {libro}"
        else:
            return f" {self.get_nombre()} ha alcanzado el límite de {self.__limite_libros} libros prestados."

    def __str__(self):
        libros = self.get_libros_prestados()
        libros_str = "\n     ".join(str(l) for l in libros) if libros else "Ninguno"
        return (
            f"Estudiante: {self.get_nombre()} {self.get_apellido()}\n"
            f"  ID      : {self.get_identificacion()}\n"
            f"  Correo  : {self.get_correo()}\n"
            f"  Carrera : {self.__carrera}\n"
            f"  Libros  : {libros_str}"
        )