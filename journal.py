from datetime import datetime

class JournalTaches:
    def __init__(self, fichier: str = "journal.txt"):
        self.fichier = fichier
        self._file = None

    def __enter__(self):
        # Ouverture du fichier en mode append avec encodage UTF-8
        self._file = open(self.fichier, "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        date_heure = datetime.now().isoformat()
        self._file.write(f"{date_heure} - {tache}\n")
        self._file.flush()  # garantit l’écriture immédiate

    def __exit__(self, exc_type, exc, tb):
        # Fermeture automatique du fichier
        if self._file:
            self._file.close()

    @classmethod
    def lire(cls, fichier: str = "journal.txt"):
        """Affiche l’historique dans l’ordre chronologique inverse"""
        try:
            with open(fichier, "r", encoding="utf-8") as f:
                lignes = f.readlines()
                for ligne in reversed(lignes):
                    print(ligne.rstrip())
        except FileNotFoundError:
            print("Aucun journal trouvé.")
