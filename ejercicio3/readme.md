# 🏦 Cuenta Bancaria — Ejercicio POO en Python

Simulación de un sistema bancario básico usando **Programación Orientada a Objetos** en Python. Implementa una clase `CuentaBancaria` con encapsulamiento, getters/setters y operaciones de depósito y retiro.

---

## 📁 Estructura del proyecto

```
├── ejercicio1_cuenta_bancaria.py   # Clase CuentaBancaria
└── main.py                         # Programa principal y pruebas
```

---

## 🧱 Clase `CuentaBancaria`

### Atributos (privados)

| Atributo           | Tipo   | Descripción                        |
|--------------------|--------|------------------------------------|
| `__numero_cuenta`  | `str`  | Identificador único de la cuenta   |
| `__titular`        | `str`  | Nombre del dueño de la cuenta      |
| `__saldo`          | `int`  | Saldo disponible en la cuenta      |
| `__fecha_apertura` | `date` | Fecha en que se abrió la cuenta    |

### Métodos

| Método                  | Descripción                                                  |
|-------------------------|--------------------------------------------------------------|
| `depositar_dinero(monto)` | Suma el monto al saldo si es mayor a 0                     |
| `retirar_dinero(monto)`   | Resta el monto al saldo si hay fondos suficientes          |
| `get_*` / `set_*`         | Getters y setters para cada atributo privado               |

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 1: CUENTA BANCARIA
==================================================

--- Cuentas registradas ---
[listado de las 4 cuentas]

--- Operaciones ---
  Depósito de $500,000 exitoso. Nuevo saldo: $5,500,000
  Retiro de $200,000 exitoso. Nuevo saldo: $5,300,000
  Fondos insuficientes. Saldo disponible: $5,300,000
  ...
```

---

## 💡 Conceptos aplicados

- **Encapsulamiento**: todos los atributos son privados (`__atributo`) y se acceden mediante getters y setters.
- **Validaciones**: los métodos de depósito y retiro validan montos positivos y saldo suficiente antes de operar.
- **Módulos**: la clase se importa desde un archivo separado para mantener el código organizado.

---

## 📋 Requisitos

- Python 3.6 o superior
- Módulo estándar `datetime` (incluido en Python)