class CompteurPage:
    # Attribut de classe (commun à toutes les pages)
    total_visites = 0

    def __init__(self, url: str):
        # Attributs d’instance
        self.url = url
        self.visites_par_page = 0

        # Chaque création de page compte comme une visite globale
        CompteurPage.total_visites += 1

    def afficher_stats(self) -> str:
        return f"Page {self.url} — visites globales : {CompteurPage.total_visites}"

    def enregistrer_lecture(self):
        # Incrémente les visites de cette page
        self.visites_par_page += 1
        # Incrémente aussi le compteur global
        CompteurPage.total_visites += 1
