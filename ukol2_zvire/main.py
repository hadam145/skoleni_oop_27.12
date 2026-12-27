from lide.clovek import Clovek
from lide.programator import Programator
from ukol2_zvire.zvire import Zvire

petr = Clovek("Petr",15)

filip = Programator("Filip", 23, "C#")

print(petr)
print(filip)

zvire = Zvire(5,"Modre")

lide = [
    petr,
    filip,
    zvire
]

for clovek in lide:
    try:
        print(clovek.pozdrav())
    except:
        print("Zvire nema pozdrav")

for clovek in lide:
    print(clovek)


print(lide[1].jazyk)