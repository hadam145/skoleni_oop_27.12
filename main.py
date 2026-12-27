from kalkulacka import Kalkulacka

kalkulacka = Kalkulacka()

x = int(input("Zadej x: "))
y = int(input("Zadej y: "))

try:
    vysledek = kalkulacka.vydel(x,y)
    print(vysledek)
except ZeroDivisionError as e:
    print("Dělení nulou!")
except Exception as e:
    print(e)
finally:
    pass
