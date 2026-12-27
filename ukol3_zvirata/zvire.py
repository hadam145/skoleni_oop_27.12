class Zvire:

    def __init__(self, pocatecni_hmotnost, barva):
        self._hmotnost = pocatecni_hmotnost
        self.barva = barva

    @property
    def letave(self):
     return self._hmotnost < 9

    def nakrm(self, vaha_zradla):
        self._hmotnost += vaha_zradla

    def vydej_zvuk(self):
        return ""

    # def vypis(self):
    #     print(f"{'létavé' if self.letave else 'nelétavé'}, {self._hmotnost}, má barvu {self.barva}")

    def __str__(self):
        return f"{'létavé' if self.letave else 'nelétavé'}, {self._hmotnost}, má barvu {self.barva}"
