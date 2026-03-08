# 🚗 Automóvil — Ejercicio POO en Python (Composición)

Simulación de un sistema de automóviles usando **Programación Orientada a Objetos** en Python. Implementa dos clases (`Motor` y `Automovil`) que demuestran el principio de **composición**, donde un automóvil contiene un motor como parte de su estructura.

---

## 📁 Estructura del proyecto

```
├── ejercicio2_automovil.py   # Clases Motor y Automovil
└── main.py                   # Programa principal y pruebas
```

---

## 🧱 Clases

### `Motor`

| Atributo             | Tipo  | Descripción                              |
|----------------------|-------|------------------------------------------|
| `__cilindrada`       | `int` | Cilindrada del motor en cc               |
| `__tipo_combustible` | `str` | Tipo de combustible (Gasolina, Diesel…)  |
| `__potencia`         | `int` | Potencia del motor en HP                 |

### `Automovil`

| Atributo  | Tipo    | Descripción                        |
|-----------|---------|------------------------------------|
| `__marca` | `str`   | Marca del automóvil                |
| `__modelo`| `str`   | Modelo del automóvil               |
| `__anio`  | `int`   | Año de fabricación                 |
| `__color` | `str`   | Color del automóvil                |
| `__motor` | `Motor` | Objeto Motor asociado al automóvil |

Ambas clases implementan `get_*` / `set_*` para cada atributo privado y un método `__str__` para su representación en texto.

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 2: AUTOMOVIL (Composición)
==================================================

--- Automóviles registrados ---
2022 Toyota Corolla (Blanco) | Motor(2000cc, Gasolina, 150HP)
2021 Renault Duster (Gris)   | Motor(1600cc, Diesel, 110HP)
2023 BMW Serie 3 (Negro)     | Motor(3000cc, Gasolina, 250HP)
2020 Chevrolet Spark (Rojo)  | Motor(1000cc, Eléctrico, 90HP)
```

---

## 💡 Conceptos aplicados

- **Composición**: `Automovil` contiene una instancia de `Motor` como atributo, modelando una relación *"tiene un"* (has-a).
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.
- **`__str__`**: ambas clases sobreescriben este método para mostrar su información de forma legible.
- **Módulos**: las clases se importan desde un archivo separado para mantener el código organizado.

---

## 📋 Requisitos

- Python 3.6 o superior
- Sin dependencias externas