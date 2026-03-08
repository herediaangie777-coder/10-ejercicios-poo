from terrestres import Terrestres
from barcos     import Barcos


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 8: VEHÍCULOS (Herencia y Polimorfismo)")

    
    t1 = Terrestres("Toyota",  "Hilux",   5, 4)
    t2 = Terrestres("Mazda",   "CX-5",    5, 4)

   
    b1 = Barcos("Beneteau", "Oceanis 40", 8, "Vela")
    b2 = Barcos("Yamaha",   "242X",       6, "Motor")

    vehiculos = [t1, t2, b1, b2]

    
    print("\n--- Vehículos registrados ---")
    for v in vehiculos:
        print(f"  {v}")

    
    print("\n--- Movimiento (polimorfismo) ---")
    for v in vehiculos:
        v.mover()

    
    print("\n--- Acciones específicas ---")
    t1.frenar()
    t2.frenar()
    b1.anclar()
    b2.anclar()

    
    print("\n--- Modificaciones ---")
    t1.set_numero_ruedas(6)
    print(f"  Ruedas de {t1.get_marca()} {t1.get_modelo()} actualizadas.")
    print(f"  {t1}")

    b1.set_tipo_propulsion("Motor auxiliar")
    print(f"  Propulsión de {b1.get_marca()} {b1.get_modelo()} actualizada.")
    print(f"  {b1}")


if __name__ == "__main__":
    main()