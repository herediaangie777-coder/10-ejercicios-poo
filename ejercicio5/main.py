from jugador import Jugador
from ejercicio5.ejercicio5_equipo  import Equipo


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 5: EQUIPO DE FÚTBOL (Agregación)")

   
    j1 = Jugador("Carlos Pérez",   24, "Delantero",  9)
    j2 = Jugador("Luis García",    28, "Mediocampista", 8)
    j3 = Jugador("Andrés López",   22, "Defensa",    4)
    j4 = Jugador("Mario Ramírez",  30, "Portero",    1)
    j5 = Jugador("Sergio Mendoza", 26, "Defensa",    5)

   
    eq1 = Equipo("Atlético FC",  "Bogotá",   "Juan Martínez")
    eq2 = Equipo("Deportivo SC", "Medellín", "Pedro Sánchez")

    
    print("\n--- Agregando jugadores a Atlético FC ---")
    eq1.agregar_jugador(j1)
    eq1.agregar_jugador(j2)
    eq1.agregar_jugador(j3)
    eq1.agregar_jugador(j4)

    
    print("\n--- Agregando jugadores a Deportivo SC ---")
    eq2.agregar_jugador(j3)   
    eq2.agregar_jugador(j5)

    
    eq1.mostrar_plantilla()
    eq2.mostrar_plantilla()

    
    print("\n--- Removiendo jugador ---")
    eq1.remover_jugador(j2)
    eq1.remover_jugador(j5)   

   
    print("\n--- Estado final de los equipos ---")
    for eq in [eq1, eq2]:
        print(eq)


if __name__ == "__main__":
    main()