x = int(input("Entrez le nombre x : "))
y = int(input("Entrez le nombre y : "))

print("Somme :", x + y)
print("Différence :", x - y)
print("Produit :", x * y)
if y != 0:
    print("Quotient :", x / y)
    print("Reste de la division entière :", x % y)
else:
    print("Division par zéro impossible pour le quotient et le reste.")