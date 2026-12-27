# Definice třídy Clovek
class Clovek:
    # Atributy třídy Clovek
    jmeno = ""
    vek = 0

    # Metoda pozdrav, má atribut self (má každá metoda v pythonu)
    # přijímá parametr typ_pozdravu
    def pozdrav(self, typ_pozdravu):
        return f"{typ_pozdravu}, jsem {self.jmeno}, mám {self.vek} let."