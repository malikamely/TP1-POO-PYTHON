from article import Article

# Création des articles
a1 = Article("A001", "Clavier", 25.50, 10)
a2 = Article("A002", "Souris", 15.00, 20)
a3 = Article("A003", "Écran", 180.00, 5)

articles = [a1, a2, a3]

# Affichage des articles
for article in articles:
    print(article)

print("-" * 40)

# Calcul de la valeur totale de l'inventaire
total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

print("-" * 40)

# Approvisionnement (optionnel)
a1.approvisionner(5)
a3.approvisionner(2)

# Affichage après approvisionnement
for article in articles:
    print(article)
