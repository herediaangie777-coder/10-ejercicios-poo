from mamifero import Mamifero
from aves     import Aves
from cuidador import Cuidador
from jaula    import Jaula


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 10: ZOOLÓGICO (Herencia, Polimorfismo y Asociación)")

   
    cu1 = Cuidador("Roberto Díaz",  10)
    cu2 = Cuidador("Laura Méndez",   7)

    
    m1 = Mamifero("Simba",   5, "León",       "Corto")
    m2 = Mamifero("Baloo",   8, "Oso pardo",  "Largo")
    m3 = Mamifero("Nala",    4, "Leona",      "Corto")
    a1 = Aves("Pico",        3, "Tucán",      45)
    a2 = Aves("Aguila",      6, "Águila real", 200)

    
    j1 = Jaula(1, 3, cu1)
    j2 = Jaula(2, 2, cu2)

    
    print("\n--- Asignando animales ---")
    j1.agregar_animal(m1)
    j1.agregar_animal(m2)
    j1.agregar_animal(a1)
    j1.agregar_animal(m3)   

    j2.agregar_animal(a2)
    j2.agregar_animal(m3)

    
    j1.mostrar_info()
    j2.mostrar_info()

    
    print("\n--- Sonidos (polimorfismo) ---")
    for animal in [m1, m2, m3, a1, a2]:
        animal.hacer_sonido()

    
    print("\n--- Acciones específicas ---")
    m1.amamantar()
    a1.volar()
    a2.volar()

    
    print("\n--- Reasignando cuidador ---")
    j1.set_cuidador(cu2)
    print(f"  Jaula #1 ahora tiene a: {j1.get_cuidador().get_nombre()}")
    print(f"  {cu1}")   

if __name__ == "__main__":
    main()
