from compteur_page import CompteurPage

# Création des pages
p1 = CompteurPage("https://example.com/")
p2 = CompteurPage("https://example.com/blog")
p3 = CompteurPage("https://example.com/contact")

# Affichage des statistiques après création
for p in (p1, p2, p3):
    print(p.afficher_stats())

print("Total des visites après création :", CompteurPage.total_visites)

print("-" * 40)

# Enregistrer des lectures
p1.enregistrer_lecture()
p1.enregistrer_lecture()
p2.enregistrer_lecture()

# Affichage des statistiques détaillées
print("Visites p1 :", p1.visites_par_page)
print("Visites p2 :", p2.visites_par_page)
print("Visites p3 :", p3.visites_par_page)
print("Visites globales :", CompteurPage.total_visites)
