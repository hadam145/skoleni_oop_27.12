from ukol3_zvirata.kachna import Kachna
from ukol3_zvirata.kocka import Kocka
from ukol3_zvirata.pes import Pes

zvirata = [
    Kocka(5,"Cerna",10),
    Pes(10, "Zluty", True),
    Kachna(15,"Ruzova",False)
]

for zvire in zvirata:
    print(zvire)

for zvire in zvirata:
    print(zvire.vrat_zvuk())