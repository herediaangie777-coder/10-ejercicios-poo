class Usuario:
    def __init__(self, identificacion, nombre, apellido, correo):
        self.__identificacion = identificacion
        self.__nombre = nombre
        self.__apellido = apellido
        self.__correo = correo
        self.__libros_prestados = []

    def get_identificacion(self):
        return self.__identificacion

    def get_nombre(self):
        return self.__nombre

    def get_apellido(self):
        return self.__apellido

    def get_correo(self):
        return self.__correo

    def get_libros_prestados(self):
        return self.__libros_prestados

    def set_identificacion(self, nueva_identificacion):
        if len(nueva_identificacion) > 0:
            self.__identificacion = nueva_identificacion
        else:
            print("La identificacion no puede estar vacia.")

    def set_nombre(self, nuevo_nombre):
        if len(nuevo_nombre) > 0:
            self.__nombre = nuevo_nombre
        else:
            print("El nombre no puede estar vacio.")

    def set_apellido(self, nuevo_apellido):
        if len(nuevo_apellido) > 0:
            self.__apellido = nuevo_apellido
        else:
            print("El apellido no puede estar vacio.")

    def set_correo(self, nuevo_correo):
        self.__correo = nuevo_correo

    def _agregar_libro(self, libro):
        self.__libros_prestados.append(libro)