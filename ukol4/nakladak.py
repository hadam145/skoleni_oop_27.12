from ukol4.nakladak_exception import NakladakException


class Nakladak:

    def __init__(self):
        self._naklad = 0

    def naloz(self, hmotnost):
        self._naklad += hmotnost

    def vyloz(self, hmotnost):
        if hmotnost > self._naklad:
            raise NakladakException("Nelze vyložit více než je naklad")
        self._naklad -= hmotnost

    def vypis(self):
        print(f"Mám naloženo {self._naklad} kg.")