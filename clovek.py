# Definice třídy Clovek
class Clovek:
    # Atributy třídy Clovek
    jmeno = ""
    vek = 0

    # Konstruktor, přebírá jmeno, vek a nastaví hodnoty těchto atributů
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    # Metoda pozdrav, má atribut self (má každá metoda v pythonu)
    # přijímá parametr typ_pozdravu
    def pozdrav(self, typ_pozdravu = "Dobrý den"):
        return f"{typ_pozdravu}, jsem {self.jmeno}, mám {self.vek} let."

    # Definice třídy Clovek