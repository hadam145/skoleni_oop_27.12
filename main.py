from clovek import Clovek

# karel je instance vytvořená podle třídy Clovek
karel = Clovek("Karel",42)
# # přiřazení hodnoty atributu jmeno
# karel.jmeno = "Karel"
# # přiřazení hodnoty atributu vek
# karel.vek = 42

# lenka je další instance vytvořená podle třídy Clovek
lenka = Clovek("Lenka",20)
lenka.jmeno = "Míša"
# lenka.vek = 20

petr = Clovek("Petr",30)
# petr.jmeno = "Petr"
# petr.vek = 30

print(petr.pozdrav())

print(karel.pozdrav("Cau"))
print(lenka.pozdrav("Ahoj"))
