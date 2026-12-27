class Kalkulacka:
    def vydel(self, a,b):
        if b == 0:
            raise ZeroDivisionError("Nelze dělit 0!")
        return a/b
