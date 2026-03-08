# 📚 Sistema de Gestión de Biblioteca

Sistema orientado a objetos en Python para gestionar préstamos de libros entre estudiantes y profesores de una universidad.

---

## 📁 Estructura del Proyecto

```
├── ejercicio1/
│   └── libro.py          # Clase Libro
├── usuario.py            # Clase base Usuario
├── estudiante.py         # Clase Estudiante (hereda de Usuario)
├── profesor.py           # Clase Profesor (hereda de Usuario)
└── main.py               # Script principal de ejecución
```

---

## 🏗️ Diagrama de Clases

```
Usuario (clase base)
├── identificacion
├── nombre
├── apellido
├── correo
└── libros_prestados
    ├── Estudiante
    │   ├── carrera
    │   └── limite_libros = 3
    └── Profesor
        ├── departamento
        └── limite_libros = 5
```

---

## 📦 Clases

### `Libro` — `ejercicio1/libro.py`

Representa un libro del catálogo de la biblioteca.

| Atributo    | Tipo   | Descripción                          |
|-------------|--------|--------------------------------------|
| `isbn`      | `str`  | Identificador único del libro        |
| `titulo`    | `str`  | Título del libro                     |
| `autor`     | `str`  | Nombre del autor                     |
| `anio`      | `int`  | Año de publicación                   |
| `popular`   | `bool` | Indica si el libro es popular (`False` por defecto) |

```python
libro = Libro("978-0-06-112008-4", "Cien años de soledad", "Gabriel García Márquez", 1967)
libro.set_popular(True)
print(libro)  # "Cien años de soledad" de Gabriel García Márquez (1967)  (Popular)
```

---

### `Usuario` — `usuario.py`

Clase base abstracta para todos los usuarios del sistema.

| Atributo           | Tipo   | Descripción                          |
|--------------------|--------|--------------------------------------|
| `identificacion`   | `str`  | ID único del usuario                 |
| `nombre`           | `str`  | Nombre del usuario                   |
| `apellido`         | `str`  | Apellido del usuario                 |
| `correo`           | `str`  | Correo electrónico                   |
| `libros_prestados` | `list` | Lista de libros actualmente prestados |

> **Nota:** `_agregar_libro()` es un método protegido utilizado internamente por las subclases.

---

### `Estudiante` — `estudiante.py`

Extiende `Usuario`. Representa a un estudiante universitario.

| Atributo        | Valor | Descripción                    |
|-----------------|-------|--------------------------------|
| `carrera`       | —     | Carrera universitaria          |
| `limite_libros` | `3`   | Máximo de libros que puede tener prestados |

```python
estudiante = Estudiante("E001", "Juan", "Pérez", "juan@uni.edu", "Ingeniería Informática")
print(estudiante.prestar_libro(libro1))  # Juan ha prestado: "Cien años de soledad"...
```

---

### `Profesor` — `profesor.py`

Extiende `Usuario`. Representa a un profesor universitario.

| Atributo        | Valor | Descripción                    |
|-----------------|-------|--------------------------------|
| `departamento`  | —     | Departamento académico         |
| `limite_libros` | `5`   | Máximo de libros que puede tener prestados |

```python
profesor = Profesor("P001", "Ana", "Smith", "smith@uni.edu", "Departamento de Física")
print(profesor.prestar_libro(libro1))  # Prof. Ana ha prestado: "Cien años de soledad"...
```

---

## ▶️ Ejecución

```bash
python main.py
```

El script principal realiza las siguientes acciones:

1. Crea **5 libros** en el catálogo
2. Marca "Cien años de soledad" como **popular**
3. Crea **6 estudiantes** y **6 profesores**
4. Asigna al menos **3 libros** a cada usuario
5. Muestra el **catálogo completo** de libros
6. Lista todos los **estudiantes** con sus libros prestados
7. Lista todos los **profesores** con sus libros prestados

---

## 📋 Reglas de Negocio

| Tipo de usuario | Límite de préstamos |
|-----------------|---------------------|
| Estudiante      | 3 libros            |
| Profesor        | 5 libros            |

Si un usuario intenta tomar prestado un libro superando su límite, el sistema muestra un mensaje de error en lugar de registrar el préstamo.

---

## 🛠️ Requisitos

- Python 3.x
- No requiere librerías externas

---

## 💡 Conceptos de POO Aplicados

- **Encapsulamiento:** todos los atributos son privados (`__atributo`) con getters y setters
- **Herencia:** `Estudiante` y `Profesor` heredan de `Usuario`
- **Polimorfismo:** cada subclase implementa su propio método `prestar_libro()` y `__str__()`
- **Abstracción:** `Usuario` define la estructura base sin exponer la lógica interna