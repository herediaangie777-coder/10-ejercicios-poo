from datetime import date

from ejercicio3.ejercicio3_cuenta_bancaria import CuentaBancaria


def separador(titulo):
    print(f"\n{'=' * 50}")
    print(f"  {titulo}")
    print(f"{'=' * 50}")


def main():
    separador("EJERCICIO 3: CUENTA BANCARIA")

    
    c1 = CuentaBancaria("001-123", "Ana Gómez",    5_000_000, date(2020, 3,  15))
    c2 = CuentaBancaria("001-456", "Luis Pérez",   2_500_000, date(2021, 7,   1))
    c3 = CuentaBancaria("001-789", "María Torres", 8_000_000, date(2019, 11, 20))
    c4 = CuentaBancaria("001-321", "Carlos Ruiz",  1_200_000, date(2023, 1,   5))

    
    print("\n--- Cuentas registradas ---")
    for c in [c1, c2, c3, c4]:
        print(f"\n{c}")

    
    print("\n--- Operaciones ---")
    c1.depositar_dinero(500_000)
    c1.retirar_dinero(200_000)
    c1.retirar_dinero(10_000_000)   

    c2.depositar_dinero(1_000_000)
    c2.retirar_dinero(800_000)

    c3.depositar_dinero(300_000)

    c4.retirar_dinero(500_000)

if __name__ == "__main__":
    main()
