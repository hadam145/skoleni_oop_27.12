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

print(f"Jmenuji se {karel.jmeno} a mám {karel.vek} let.")
print(f"Jmenuji se {lenka.jmeno} a mám {lenka.vek} let.")
