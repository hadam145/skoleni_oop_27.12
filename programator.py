import jazyk
from clovek import Clovek

# Programator dedi z tridy Clovek (kulaté závorky ())
class Programator(Clovek):

    # Má vlastní konstruktor, volá konstruktor předka
    # Přes super()
    def __init__(self, jmeno, vek,jazyk):
        super().__init__(jmeno, vek)
        self.jazyk = jazyk

    def vrat_povolani(self):
        return "Programátor!"

    # Má vlastní metodu pozdrav, která volá přes super()
    # metodu pozdrav z předka a přidává navíc jazyk
    def pozdrav(self, typ_pozdravu = "Dobrý den"):
        return super().pozdrav() + f" programuju v {self.jazyk}"

    def __str__(self):
        return f"{self.jmeno}, {self.vek}, {self.jazyk}"



