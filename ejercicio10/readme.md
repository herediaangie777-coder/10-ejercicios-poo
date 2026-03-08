# 🦁 Zoológico — Ejercicio POO en Python (Herencia, Polimorfismo y Asociación)

Simulación de un zoológico usando **Programación Orientada a Objetos** en Python. Combina herencia, polimorfismo y asociación a través de cinco clases que modelan animales, cuidadores y jaulas.

---

## 📁 Estructura del proyecto

```
├── animal.py     # Clase base Animal
├── mamifero.py   # Subclase Mamifero
├── aves.py       # Subclase Aves
├── cuidador.py   # Clase Cuidador
├── jaula.py      # Clase Jaula
└── main.py       # Programa principal y pruebas
```

---

## 🧱 Clases

### `Animal` *(clase base)*

| Atributo     | Tipo  | Descripción           |
|--------------|-------|-----------------------|
| `__nombre`   | `str` | Nombre del animal     |
| `__edad`     | `int` | Edad en años          |
| `__especie`  | `str` | Especie del animal    |

| Método            | Descripción                                        |
|-------------------|----------------------------------------------------|
| `hacer_sonido()`  | Sonido genérico (sobreescrito en subclases)        |
| `comer()`         | Indica que el animal está comiendo                 |

---

### `Mamifero` *(hereda de Animal)*

| Atributo         | Tipo  | Descripción              |
|------------------|-------|--------------------------|
| `__tipo_pelaje`  | `str` | Tipo de pelaje           |

| Método           | Descripción                        |
|------------------|------------------------------------|
| `hacer_sonido()` | Imprime que el animal ruge/gruñe   |
| `amamantar()`    | Imprime que amamanta a sus crías   |

---

### `Aves` *(hereda de Animal)*

| Atributo               | Tipo  | Descripción                   |
|------------------------|-------|-------------------------------|
| `__envergadura_alas`   | `int` | Envergadura en centímetros    |

| Método           | Descripción                                      |
|------------------|--------------------------------------------------|
| `hacer_sonido()` | Imprime que el ave canta o pía                   |
| `volar()`        | Imprime que vuela con su envergadura             |

---

### `Cuidador`

| Atributo               | Tipo  | Descripción                  |
|------------------------|-------|------------------------------|
| `__nombre`             | `str` | Nombre del cuidador          |
| `__anios_experiencia`  | `int` | Años de experiencia          |

---

### `Jaula`

| Atributo       | Tipo           | Descripción                             |
|----------------|----------------|-----------------------------------------|
| `__numero`     | `int`          | Número identificador de la jaula        |
| `__capacidad`  | `int`          | Máximo de animales permitidos           |
| `__cuidador`   | `Cuidador`     | Cuidador asignado (asociación)          |
| `__animales`   | `list[Animal]` | Lista de animales en la jaula           |

| Método                    | Descripción                                           |
|---------------------------|-------------------------------------------------------|
| `agregar_animal(animal)`  | Agrega un animal si hay cupo disponible               |
| `mostrar_info()`          | Muestra el cuidador y todos los animales de la jaula  |

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 8: ZOOLÓGICO (Herencia, Polimorfismo y Asociación)
==================================================

--- Asignando animales ---
  Simba  asignado a jaula #1.
  Baloo  asignado a jaula #1.
  Pico   asignado a jaula #1.
  Jaula #1 está llena (capacidad: 3).

--- Sonidos (polimorfismo) ---
  Simba  ruge/gruñe.
  Baloo  ruge/gruñe.
  Nala   ruge/gruñe.
  Pico   canta/pía.
  Aguila canta/pía.

--- Acciones específicas ---
  Simba  amamanta a sus crías.
  Pico   vuela con una envergadura de 45cm.
  Aguila vuela con una envergadura de 200cm.

--- Reasignando cuidador ---
  Jaula #1 ahora tiene a: Laura Méndez
  Cuidador: Roberto Díaz (10 años exp.)
```

---

## 💡 Conceptos aplicados

- **Herencia**: `Mamifero` y `Aves` extienden `Animal`, reutilizando nombre, edad y especie.
- **Polimorfismo**: `hacer_sonido()` se sobreescribe en cada subclase; al iterar la lista de animales, cada uno responde a su manera.
- **Asociación**: `Jaula` referencia a un `Cuidador` que existe de forma independiente — si la jaula se elimina o el cuidador se reasigna, este último sigue existiendo.
- **Agregación**: `Jaula` contiene una lista de animales que también existen de forma independiente y pueden pertenecer a otras jaulas.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.

---

## 🔍 Jerarquía y relaciones entre clases

```
Animal
├── Mamifero
└── Aves

Jaula ──asociación──► Cuidador
Jaula ──agregación──► Animal (0..N)
```

---

## 📋 Requisitos

- Python 3.6 o superior
- Sin dependencias externas
