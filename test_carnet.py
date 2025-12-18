from carnet import Carnet
from contact import Contact

c = Carnet()

c.ajouter(Contact("Amina Saidi", "0612345678", "amina@example.com"))
c.ajouter(Contact("Youssef Belkhou", "0699988877", "youssef@example.com"))
c.ajouter(Contact("Said Toumi", "0677001122", "said@example.com"))

# Recherche insensible à la casse
resultat = c.recherche("sa")
for contact in resultat:
    print(contact.nom, contact.telephone)

print("-" * 30)

# Affichage complet
c.afficher_tous()

print("-" * 30)

# Propriété en lecture seule
print("Nombre de contacts :", c.nombre_contacts)
