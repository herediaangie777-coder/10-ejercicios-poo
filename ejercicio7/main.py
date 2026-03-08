from empleadofijo import EmpleadoFijo
from contratista   import Contratista


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 7: EMPLEADOS (Herencia y Polimorfismo)")

    
    ef1 = EmpleadoFijo(1, "Ana Gómez",    3_000_000, 4_500_000)
    ef2 = EmpleadoFijo(2, "Luis Pérez",   2_800_000, 3_800_000)

  
    ct1 = Contratista(3, "María Torres", 0, 75_000, 160)
    ct2 = Contratista(4, "Carlos Ruiz",  0, 50_000,  80)

    empleados = [ef1, ef2, ct1, ct2]

    
    print("\n--- Nómina de empleados ---")
    for emp in empleados:
        print(f"  {emp}")

   
    total = sum(emp.calcular_salario() for emp in empleados)
    print(f"\n  Total nómina: ${total:,.0f}")

    
    print("\n--- Modificaciones ---")
    ct1.set_horas_trabajadas(180)
    print(f"  Horas de {ct1.get_nombre()} actualizadas.")
    print(f"  {ct1}")

    ef1.set_salario_fijo(5_000_000)
    print(f"  Salario fijo de {ef1.get_nombre()} actualizado.")
    print(f"  {ef1}")


if __name__ == "__main__":
    main()