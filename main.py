from kolcsonzo import Autokolcsonzo
from szemelyauto import Szemelyauto
from teherauto import Teherauto
from berles import Berles
import random

k = Autokolcsonzo("MiniKolcsonzo")

a1 = Szemelyauto("AAA-111", "sedan", 10000, 5)
a2 = Szemelyauto("BBB-222", "suv", 15000, 7)
a3 = Teherauto("CCC-333", "truck", 20000, 3000)

k.auto_hozzaad(a1)
k.auto_hozzaad(a2)
k.auto_hozzaad(a3)

nevek = ["Bence", "Anna", "Gabor", "Lili", "Dani"]
random_nev = random.choice(nevek)

k.berlesek.append(Berles(a1, "2026-05-01", random_nev))

while True:
    print("\n1 - Berles")
    print("2 - Lemondas")
    print("3 - Berlesek listazasa")
    print("4 - Autok listazasa")
    print("0 - Kilepes")

    v = input("Valasztas: ")

    if v == "1":
        r = input("Rendszam: ")
        d = input("Datum (YYYY-MM-DD): ")
        n = input("Neved: ")
        k.auto_berles(r, d, n)

    elif v == "2":
        r = input("Rendszam: ")
        d = input("Datum (YYYY-MM-DD): ")
        n = input("Neved: ")
        k.lemondas(r, d, n)

    elif v == "3":
        k.listaz()

    elif v == "4":
        k.autok_listazasa()

    elif v == "0":
        break

    else:
        print("Hibas input")