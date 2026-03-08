# 🚗⛵ Vehículos — Ejercicio POO en Python (Herencia y Polimorfismo)

Simulación de un sistema de vehículos usando **Programación Orientada a Objetos** en Python. Implementa una clase base (`Vehiculo`) y dos subclases (`Terrestres` y `Barcos`) con comportamientos propios, demostrando **herencia**, **polimorfismo** y **extensión de métodos**.

---

## 📁 Estructura del proyecto

```
├── ejercicio6_vehiculo.py   # Clase base Vehiculo
├── terrestres.py            # Subclase Terrestres
├── barcos.py                # Subclase Barcos
└── main.py                  # Programa principal y pruebas
```

---

## 🧱 Clases

### `Vehiculo` *(clase base)*

| Atributo                | Tipo  | Descripción                     |
|-------------------------|-------|---------------------------------|
| `__marca`               | `str` | Marca del vehículo              |
| `__modelo`              | `str` | Modelo del vehículo             |
| `__capacidad_pasajeros` | `int` | Número máximo de pasajeros      |

| Método    | Descripción                                      |
|-----------|--------------------------------------------------|
| `mover()` | Indica que el vehículo está en movimiento (sobreescrito en subclases) |

---

### `Terrestres` *(hereda de Vehiculo)*

| Atributo          | Tipo  | Descripción             |
|-------------------|-------|-------------------------|
| `__numero_ruedas` | `int` | Número de ruedas        |

| Método      | Descripción                                        |
|-------------|----------------------------------------------------|
| `mover()`   | Indica que avanza por tierra con N ruedas          |
| `frenar()`  | Indica que está frenando                           |

---

### `Barcos` *(hereda de Vehiculo)*

| Atributo            | Tipo  | Descripción                          |
|---------------------|-------|--------------------------------------|
| `__tipo_propulsion` | `str` | Tipo de propulsión (Vela, Motor…)    |

| Método      | Descripción                                        |
|-------------|----------------------------------------------------|
| `mover()`   | Indica que navega con su tipo de propulsión        |
| `anclar()`  | Indica que el barco está anclado                   |

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 6: VEHÍCULOS (Herencia y Polimorfismo)
==================================================

--- Vehículos registrados ---
  [Terrestres] Toyota Hilux | Pasajeros: 5 | Ruedas: 4
  [Terrestres] Mazda CX-5   | Pasajeros: 5 | Ruedas: 4
  [Barcos] Beneteau Oceanis 40 | Pasajeros: 8 | Propulsión: Vela
  [Barcos] Yamaha 242X         | Pasajeros: 6 | Propulsión: Motor

--- Movimiento (polimorfismo) ---
  Toyota Hilux avanza por tierra con 4 ruedas.
  Mazda CX-5   avanza por tierra con 4 ruedas.
  Beneteau Oceanis 40 navega con propulsión Vela.
  Yamaha 242X         navega con propulsión Motor.

--- Acciones específicas ---
  Toyota Hilux frenando con 4 ruedas.
  Mazda CX-5   frenando con 4 ruedas.
  Beneteau Oceanis 40 está anclado.
  Yamaha 242X         está anclado.
```

---

## 💡 Conceptos aplicados

- **Herencia**: `Terrestres` y `Barcos` extienden `Vehiculo` usando `super().__init__()`, reutilizando marca, modelo y capacidad.
- **Polimorfismo**: `mover()` se sobreescribe en cada subclase con comportamiento distinto; al iterar la lista de vehículos, cada uno responde a su manera.
- **Extensión de `__str__`**: las subclases llaman a `super().__str__()` y le agregan su atributo propio, evitando duplicar código.
- **Métodos exclusivos**: `frenar()` solo existe en `Terrestres` y `anclar()` solo en `Barcos`, reflejando comportamientos propios de cada tipo.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.

---

## 🔍 Jerarquía de clases

```
Vehiculo
├── Terrestres
└── Barcos
```

---

## 📋 Requisitos

- Python 3.6 o superior
- Sin dependencias externas