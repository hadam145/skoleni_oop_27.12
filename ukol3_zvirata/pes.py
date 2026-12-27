from ukol3_zvirata.zvire import Zvire

class Pes(Zvire):

    def __init__(self, pocatecni_hmotnost, barva, obojek):
        super().__init__(pocatecni_hmotnost, barva)
        self.obojek = obojek

    def vrat_zvuk(self):
        return "Haf haf"