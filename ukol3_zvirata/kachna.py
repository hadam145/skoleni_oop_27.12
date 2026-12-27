from ukol3_zvirata.zvire import Zvire

class Kachna(Zvire):

    def __init__(self, pocatecni_hmotnost, barva, peri):
        super().__init__(pocatecni_hmotnost, barva)
        self.peri = peri

    def vrat_zvuk(self):
        return "Quack quack"