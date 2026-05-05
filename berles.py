from datetime import datetime

class Berles:

    def __init__(self, auto, datum, nev):
        self.auto = auto
        self.nev = nev

        try:
            self.datum = datetime.strptime(datum, "%Y-%m-%d")
        except:
            print("Hibas datum!")
            self.datum = None

    def __str__(self):
        if self.datum:
            return f"{self.auto.info()} - {self.datum.strftime('%Y-%m-%d')} - {self.nev} - {self.auto.get_ar()} Ft"
        else:
            return "Hibas berles"