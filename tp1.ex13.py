quantite = int(input("Entrez la quantité achetée : "))
prix_unitaire = float(input("Entrez le prix unitaire : "))

prix_total = quantite * prix_unitaire
montant_reduction = prix_total * 0.15
prix_final = prix_total - montant_reduction

print("Prix total avant réduction :", prix_total, "MAD")
print("Montant de la réduction (15%) :", montant_reduction, "MAD")
print("Prix final à payer :", prix_final, "MAD")