from convertisseur import Convertisseur

montant = 100

print("Avant mise à jour :", Convertisseur.vers_dh(montant))

Convertisseur.mettre_a_jour_taux(11.2)

print("Après mise à jour  :", Convertisseur.vers_dh(montant))

# Test conversion inverse
print("1000 DH en EUR :", Convertisseur.vers_eur(1000))
