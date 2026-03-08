# 🛒 Pedidos — Ejercicio POO en Python (Composición)

Simulación de un sistema de pedidos en línea usando **Programación Orientada a Objetos** en Python. Implementa tres clases (`Cliente`, `Producto` y `Pedido`) donde `Pedido` agrupa a las demás en una relación de **composición**: los clientes y productos viven dentro del contexto del pedido.

---

## 📁 Estructura del proyecto

```
├── cliente.py    # Clase Cliente
├── producto.py   # Clase Producto
├── pedido.py     # Clase Pedido (clase principal)
└── main.py       # Programa principal y pruebas
```

---

## 🧱 Clases

### `Cliente`

| Atributo      | Tipo  | Descripción             |
|---------------|-------|-------------------------|
| `__nombre`    | `str` | Nombre del cliente      |
| `__email`     | `str` | Correo electrónico      |
| `__telefono`  | `str` | Número de teléfono      |

---

### `Producto`

| Atributo    | Tipo  | Descripción              |
|-------------|-------|--------------------------|
| `__codigo`  | `str` | Código único del producto|
| `__nombre`  | `str` | Nombre del producto      |
| `__precio`  | `int` | Precio del producto      |

---

### `Pedido`

| Atributo    | Tipo            | Descripción                        |
|-------------|-----------------|------------------------------------|
| `__cliente` | `Cliente`       | Cliente dueño del pedido           |
| `__fecha`   | `date`          | Fecha del pedido                   |
| `__items`   | `list[Producto]`| Lista de productos agregados       |
| `__total`   | `int`           | Total acumulado del pedido         |

| Método                    | Descripción                                              |
|---------------------------|----------------------------------------------------------|
| `agregar_item(producto)`  | Agrega un producto a la lista y actualiza el total       |
| `mostrar_pedido()`        | Imprime el detalle completo del pedido con total         |

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 7: PEDIDOS (Composición)
==================================================

--- Armando pedido de Ana ---
  Producto 'Laptop'  agregado al pedido.
  Producto 'Mouse'   agregado al pedido.
  Producto 'Teclado' agregado al pedido.

  === Pedido de Ana Gómez (2024-11-15) ===
  - [P001] Laptop   - $3,500,000
  - [P002] Mouse    - $80,000
  - [P003] Teclado  - $150,000
  TOTAL: $3,730,000

--- Resumen de pedidos ---
  Pedido | Cliente: Ana Gómez  | Fecha: 2024-11-15 | Items: 3 | Total: $3,730,000
  Pedido | Cliente: Luis Pérez | Fecha: 2024-11-16 | Items: 3 | Total: $1,530,000
```

---

## 💡 Conceptos aplicados

- **Composición**: `Pedido` crea y posee objetos `Cliente` y `Producto` — si el pedido desaparece, sus componentes también.
- **Acumulación dinámica**: `agregar_item()` actualiza `__total` en tiempo real al agregar cada producto, sin necesidad de recalcular.
- **Delegación**: `mostrar_pedido()` y `__str__` delegan la representación de cada objeto a sus propios métodos `__str__`.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.
- **Módulos**: cada clase está en su propio archivo e importada donde se necesita.

---

## 🔍 Relación entre clases

```
Pedido
├── Cliente   (1 cliente por pedido)
└── Producto  (N productos por pedido)
```

---

## 📋 Requisitos

- Python 3.6 o superior
- Módulo estándar `datetime` (incluido en Python)