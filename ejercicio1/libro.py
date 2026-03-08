class Libro:
    def __init__(self, isbn, titulo, autor, anio):
        self.__isbn = isbn
        self.__titulo = titulo
        self.__autor = autor
        self.__anio = anio
        self.__popular = False


    def get_isbn(self):
        return self.__isbn

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_anio(self):
        return self.__anio

    def es_popular(self):
        return self.__popular

   
    def set_isbn(self, nuevo_isbn):
        if len(nuevo_isbn) > 0:
            self.__isbn = nuevo_isbn
        else:
            print("El ISBN no puede estar vacío.")

    def set_titulo(self, nuevo_titulo):
        if len(nuevo_titulo) > 0:
            self.__titulo = nuevo_titulo
        else:
            print("El título no puede estar vacío.")

    def set_autor(self, nuevo_autor):
        if len(nuevo_autor) > 0:
            self.__autor = nuevo_autor
        else:
            print("El autor no puede estar vacío.")

    def set_anio(self, nuevo_anio):
        self.__anio = nuevo_anio

    def set_popular(self, valor: bool):
        self.__popular = valor

    def __str__(self):
        popular_str = "  (Popular)" if self.__popular else ""
        return f'"{self.__titulo}" de {self.__autor} ({self.__anio}){popular_str}'