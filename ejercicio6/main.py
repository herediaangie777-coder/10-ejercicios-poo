from circulo    import Circulo
from rectangulo import Rectangulo


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 6: FORMAS GEOMÉTRICAS (Herencia)")

    
    c1 = Circulo("Rojo",    5)
    c2 = Circulo("Azul",    3)
    r1 = Rectangulo("Verde",    10, 4)
    r2 = Rectangulo("Amarillo",  7, 2)

    formas = [c1, c2, r1, r2]

    
    print("\n--- Información de formas ---")
    for forma in formas:
        forma.mostrar_informacion()

    
    print("\n--- Representación de objetos ---")
    for forma in formas:
        print(f"  {forma}")

   
    print("\n--- Modificaciones ---")
    c1.set_radio(8)
    print(f"  Radio de c1 actualizado.")
    c1.mostrar_informacion()

    r1.set_base(15)
    r1.set_color("Naranja")
    print(f"  Base y color de r1 actualizados.")
    r1.mostrar_informacion()


if __name__ == "__main__":
    main()