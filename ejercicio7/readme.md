# 👔 Empleados — Ejercicio POO en Python (Herencia y Polimorfismo)

Simulación de un sistema de nómina usando **Programación Orientada a Objetos** en Python. Implementa una clase base (`Empleado`) y dos subclases (`EmpleadoFijo` y `Contratista`) con diferentes formas de calcular el salario, demostrando **herencia** y **polimorfismo**.

---

## 📁 Estructura del proyecto

```
├── ejercicio5_empleado.py   # Clase base Empleado
├── empleadofijo.py          # Subclase EmpleadoFijo
├── contratista.py           # Subclase Contratista
└── main.py                  # Programa principal y pruebas
```

---

## 🧱 Clases

### `Empleado` *(clase base)*

| Atributo    | Tipo  | Descripción              |
|-------------|-------|--------------------------|
| `__id`      | `int` | Identificador del empleado |
| `__nombre`  | `str` | Nombre completo          |
| `__salario` | `int` | Salario base             |

| Método              | Descripción                                          |
|---------------------|------------------------------------------------------|
| `calcular_salario()` | Retorna el salario base (sobreescrito en subclases) |

---

### `EmpleadoFijo` *(hereda de Empleado)*

| Atributo         | Tipo  | Descripción        |
|------------------|-------|--------------------|
| `__salario_fijo` | `int` | Salario mensual fijo |

**Salario calculado:** `salario_fijo`

---

### `Contratista` *(hereda de Empleado)*

| Atributo             | Tipo  | Descripción                   |
|----------------------|-------|-------------------------------|
| `__tarifa_hora`      | `int` | Valor pagado por hora         |
| `__horas_trabajadas` | `int` | Número de horas trabajadas    |

**Salario calculado:** `tarifa_hora × horas_trabajadas`

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 5: EMPLEADOS (Herencia y Polimorfismo)
==================================================

--- Nómina de empleados ---
  [EmpleadoFijo] ID: 1 | Nombre: Ana Gómez    | Salario: $4,500,000
  [EmpleadoFijo] ID: 2 | Nombre: Luis Pérez   | Salario: $3,800,000
  [Contratista]  ID: 3 | Nombre: María Torres | Salario: $12,000,000
  [Contratista]  ID: 4 | Nombre: Carlos Ruiz  | Salario: $4,000,000

  Total nómina: $24,300,000

--- Modificaciones ---
  Horas de María Torres actualizadas.
  [Contratista] ID: 3 | Nombre: María Torres | Salario: $13,500,000
  Salario fijo de Ana Gómez actualizado.
  [EmpleadoFijo] ID: 1 | Nombre: Ana Gómez   | Salario: $5,000,000
```

---

## 💡 Conceptos aplicados

- **Herencia**: `EmpleadoFijo` y `Contratista` extienden `Empleado` con `super().__init__()`, reutilizando id, nombre y salario base.
- **Polimorfismo**: `calcular_salario()` se sobreescribe en cada subclase con su propia lógica; `__str__` en la clase base lo llama automáticamente para cualquier tipo de empleado.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.
- **`__class__.__name__`**: `__str__` usa este atributo para mostrar dinámicamente el tipo real del objeto (`EmpleadoFijo` o `Contratista`).

---

## 🔍 Jerarquía de clases

```
Empleado
├── EmpleadoFijo
└── Contratista
```

---

## 📋 Requisitos

- Python 3.6 o superior
- Sin dependencias externas