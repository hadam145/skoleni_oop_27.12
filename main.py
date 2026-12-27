from clovek import Clovek

# karel je instance vytvořená podle třídy Clovek
karel = Clovek()
# přiřazení hodnoty atributu jmeno
karel.jmeno = "Karel"
# přiřazení hodnoty atributu vek
karel.vek = 42

# lenka je další instance vytvořená podle třídy Clovek
lenka = Clovek()
lenka.jmeno = "Lenka"
lenka.vek = 20

print(karel.pozdrav("Dobrý den"))
print(lenka.pozdrav("Ahoj"))
