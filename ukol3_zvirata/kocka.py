from ukol3_zvirata.zvire import Zvire
class Kocka(Zvire):

    def __init__(self, pocatecni_hmotnost, barva, vek):
        super().__init__(pocatecni_hmotnost,barva)
        self.vek = vek

    def vrat_zvuk(self):
        return "Mnau mnau"