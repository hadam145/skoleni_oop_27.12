class Nakladak:

    def __init__(self):
        self._naklad = 0

    def naloz(self, hmotnost):
        self._naklad += hmotnost

    def vyloz(self, hmotnost):
        if self._naklad - hmotnost > 0:
            self._naklad -= hmotnost
        else:
            print("Nemůžu vyložit více než je naloženo")

    def vypis(self):
        print(f"Mám naloženo {self._naklad} kg.")