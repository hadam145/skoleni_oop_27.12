from abc import ABC, abstractmethod

class Test:
    pass

# Definice třídy Clovek
class Clovek:
    # Atributy třídy Clovek
    jmeno = ""
    __vek = 0 # privátní atribut, neměl bych měnit
    _pocet_lidi = 0

    @staticmethod
    def pridej_cloveka():
        Clovek._pocet_lidi += 1

    @staticmethod
    def vrat_pocet_lidi():
        return Clovek._pocet_lidi
    #
    #
    # @abstractmethod
    # def vrat_povolani(self):
    #     pass

    @property
    def vek(self):
        return self.__vek

    @vek.setter
    def set_vek(self, novy_vek):
        if novy_vek > 0:
            self.__vek = novy_vek

    # Konstruktor, přebírá jmeno, vek a nastaví hodnoty těchto atributů
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.__vek = vek
        Clovek.pridej_cloveka()

    # Metoda pozdrav, má atribut self (má každá metoda v pythonu)
    # přijímá parametr typ_pozdravu
    def pozdrav(self, typ_pozdravu = "Dobrý den"):
        return f"{typ_pozdravu}, jsem {self.jmeno}, mám {self.__vek} let."

    # Magická metoda __str__(), upravujeme výchozí chování
    # Volá se ve chvíli, kdy se snažíme vypsat instanci do konzole
    def __str__(self):
        return f"{self.jmeno}, {self.vek}"

    # Definice třídy Clovek