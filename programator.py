from clovek import Clovek


class Programator(Clovek):

    def __init__(self, jmeno, vek, jazyk):
        super().__init__(jmeno, vek)
        self.jazyk = jazyk

    def pozdrav(self, typ_pozdravu = "Dobrý den"):
        return super().pozdrav() + f" programuju v {self.jazyk}"



