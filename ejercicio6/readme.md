# 📐 Formas Geométricas — Ejercicio POO en Python (Herencia y Polimorfismo)

Simulación de un sistema de formas geométricas usando **Programación Orientada a Objetos** en Python. Implementa una clase base abstracta (`FormaGeometrica`) y dos subclases (`Circulo` y `Rectangulo`) que demuestran **herencia** y **polimorfismo**.

---

## 📁 Estructura del proyecto

```
├── ejercicio4_formas.py   # Clase base FormaGeometrica
├── circulo.py             # Subclase Circulo
├── rectangulo.py          # Subclase Rectangulo
└── main.py                # Programa principal y pruebas
```

---

## 🧱 Clases

### `FormaGeometrica` *(clase base)*

| Atributo  | Tipo  | Descripción        |
|-----------|-------|--------------------|
| `__color` | `str` | Color de la forma  |

| Método                | Descripción                                                       |
|-----------------------|-------------------------------------------------------------------|
| `calcular_area()`     | Método abstracto — lanza `NotImplementedError` si no se sobreescribe |
| `mostrar_informacion()` | Imprime el nombre, color y área calculada de la forma          |

---

### `Circulo` *(hereda de FormaGeometrica)*

| Atributo  | Tipo    | Descripción        |
|-----------|---------|--------------------|
| `__radio` | `float` | Radio del círculo  |
| `PI`      | `float` | Constante π (math.pi) |

**Área:** `π × radio²`

---

### `Rectangulo` *(hereda de FormaGeometrica)*

| Atributo   | Tipo    | Descripción          |
|------------|---------|----------------------|
| `__base`   | `float` | Base del rectángulo  |
| `__altura` | `float` | Altura del rectángulo|

**Área:** `base × altura`

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 4: FORMAS GEOMÉTRICAS (Herencia)
==================================================

--- Información de formas ---
  Forma: Circulo    | Color: Rojo     | Área: 78.54
  Forma: Circulo    | Color: Azul     | Área: 28.27
  Forma: Rectangulo | Color: Verde    | Área: 40.00
  Forma: Rectangulo | Color: Amarillo | Área: 14.00

--- Representación de objetos ---
  Círculo(color=Rojo, radio=5)
  ...

--- Modificaciones ---
  Radio de c1 actualizado.
  Forma: Circulo | Color: Rojo | Área: 201.06
  Base y color de r1 actualizados.
  Forma: Rectangulo | Color: Naranja | Área: 60.00
```

---

## 💡 Conceptos aplicados

- **Herencia**: `Circulo` y `Rectangulo` extienden `FormaGeometrica` con `super().__init__(color)`, reutilizando atributos y métodos comunes.
- **Polimorfismo**: el método `calcular_area()` se comporta distinto en cada subclase; `mostrar_informacion()` lo llama sin saber con qué figura trabaja.
- **Abstracción**: `FormaGeometrica` define `calcular_area()` como contrato obligatorio mediante `NotImplementedError`.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.
- **`__str__`**: cada clase sobreescribe este método con su propia representación.

---

## 🔍 Jerarquía de clases

```
FormaGeometrica
├── Circulo
└── Rectangulo
```

---

## 📋 Requisitos

- Python 3.6 o superior
- Módulo estándar `math` (incluido en Python)