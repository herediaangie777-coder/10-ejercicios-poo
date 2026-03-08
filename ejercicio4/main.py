from ejercicio4.ejercicio4_automovil import Motor, Automovil


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 4: AUTOMOVIL (Composición)")

    
    m1 = Motor(2000, "Gasolina",   150)
    m2 = Motor(1600, "Diesel",     110)
    m3 = Motor(3000, "Gasolina",   250)
    m4 = Motor(1000, "Eléctrico",   90)

   
    a1 = Automovil("Toyota",    "Corolla", 2022, "Blanco", m1)
    a2 = Automovil("Renault",   "Duster",  2021, "Gris",   m2)
    a3 = Automovil("BMW",       "Serie 3", 2023, "Negro",  m3)
    a4 = Automovil("Chevrolet", "Spark",   2020, "Rojo",   m4)

    
    print("\n--- Automóviles registrados ---")
    for a in [a1, a2, a3, a4]:
        print(f"{a}")


if __name__ == "__main__":
    main()