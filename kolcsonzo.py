from berles import Berles

class Autokolcsonzo:

    def __init__(self, nev):
        self.nev = nev
        self.autok = []
        self.berlesek = []

    def auto_hozzaad(self, auto):
        self.autok.append(auto)

    def auto_berles(self, rendszam, datum, nev):

        for auto in self.autok:
            if auto.get_rendszam() == rendszam:

                uj = Berles(auto, datum, nev)

                if uj.datum is None:
                    return

                for b in self.berlesek:
                    if (b.auto.get_rendszam() == rendszam and
                        b.datum == uj.datum):
                        print("Ez az auto ezen a napon mar foglalt!")
                        return

                self.berlesek.append(uj)
                print("Sikeres berles, ar:", auto.get_ar())
                return

        print("Nincs ilyen auto")

    def lemondas(self, rendszam, datum, nev):
        talalt = False

        for b in self.berlesek:
            if (b.auto.get_rendszam() == rendszam and
                b.datum.strftime("%Y-%m-%d") == datum):

                talalt = True

                if b.nev != nev:
                    print("Ez az auto foglalt!")
                    return

                self.berlesek.remove(b)
                print("Torolve")
                return

        if not talalt:
            print("Nincs ilyen berles")

    def listaz(self):
        if len(self.berlesek) == 0:
            print("Nincs berles")
        else:
            for b in self.berlesek:
                print(b)

    def autok_listazasa(self):
        for auto in self.autok:

            foglalt_datumok = []

            for b in self.berlesek:
                if b.auto.get_rendszam() == auto.get_rendszam():
                    foglalt_datumok.append(b.datum.strftime("%Y-%m-%d"))

            if foglalt_datumok:
                print(f"{auto.info()} - {auto.get_ar()} Ft - Foglalt napok: {', '.join(foglalt_datumok)}")
            else:
                print(f"{auto.info()} - {auto.get_ar()} Ft - Nincs foglalas")