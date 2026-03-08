# ⚽ Equipo de Fútbol — Ejercicio POO en Python (Agregación)

Simulación de un sistema de equipos de fútbol usando **Programación Orientada a Objetos** en Python. Implementa dos clases (`Jugador` y `Equipo`) que demuestran el principio de **agregación**, donde un jugador puede existir de forma independiente y pertenecer a varios equipos.

---

## 📁 Estructura del proyecto

```
├── jugador.py              # Clase Jugador
├── ejercicio3_equipo.py    # Clase Equipo
└── main.py                 # Programa principal y pruebas
```

---

## 🧱 Clases

### `Jugador`

| Atributo            | Tipo  | Descripción                |
|---------------------|-------|----------------------------|
| `__nombre`          | `str` | Nombre completo del jugador|
| `__edad`            | `int` | Edad del jugador           |
| `__posicion`        | `str` | Posición en el campo       |
| `__numero_camiseta` | `int` | Número de camiseta         |

### `Equipo`

| Atributo       | Tipo            | Descripción                    |
|----------------|-----------------|--------------------------------|
| `__nombre`     | `str`           | Nombre del equipo              |
| `__ciudad`     | `str`           | Ciudad del equipo              |
| `__entrenador` | `str`           | Nombre del entrenador          |
| `__jugadores`  | `list[Jugador]` | Lista de jugadores (máx. 24)   |

### Métodos de `Equipo`

| Método                     | Descripción                                          |
|----------------------------|------------------------------------------------------|
| `agregar_jugador(jugador)` | Agrega un jugador si hay cupo (máximo 24)            |
| `remover_jugador(jugador)` | Elimina un jugador si pertenece al equipo            |
| `mostrar_plantilla()`      | Imprime la plantilla completa con jugadores          |

---

## ▶️ Ejecución

```bash
python main.py
```

### Salida esperada

```
==================================================
  EJERCICIO 3: EQUIPO DE FÚTBOL (Agregación)
==================================================

--- Agregando jugadores a Atlético FC ---
  Carlos Pérez agregado al equipo Atlético FC.
  Luis García agregado al equipo Atlético FC.
  ...

  === Plantilla: Atlético FC (Bogotá) ===
  Entrenador: Juan Martínez
  #9 Carlos Pérez (Delantero, 24 años)
  ...

--- Removiendo jugador ---
  Luis García removido del equipo Atlético FC.
  Sergio Mendoza no pertenece a este equipo.
```

---

## 💡 Conceptos aplicados

- **Agregación**: `Equipo` contiene una lista de objetos `Jugador`, pero los jugadores existen de forma independiente — un mismo jugador puede pertenecer a varios equipos simultáneamente.
- **Encapsulamiento**: todos los atributos son privados y se acceden mediante getters y setters.
- **Validaciones**: `agregar_jugador` controla el límite de 24 jugadores; `remover_jugador` verifica que el jugador pertenezca al equipo antes de eliminarlo.
- **`__str__`**: ambas clases sobreescriben este método para una representación legible.
- **Módulos**: cada clase está en su propio archivo para mantener el código organizado.

---

## 🔍 Diferencia entre Composición y Agregación

| Concepto       | Relación   | Ejemplo en este proyecto                            |
|----------------|------------|-----------------------------------------------------|
| Composición    | *"tiene un"* | Un `Automovil` crea y posee su `Motor`            |
| **Agregación** | *"usa un"*   | Un `Equipo` referencia `Jugadores` ya existentes  |

En la agregación, si el equipo desaparece, los jugadores siguen existiendo.

---

## 📋 Requisitos

- Python 3.6 o superior
- Sin dependencias externas