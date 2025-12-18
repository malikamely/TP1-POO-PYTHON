from datetime import datetime

class Article:
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    def valeur_stock(self) -> float:
        return self.prix_ht * self.stock

    def approvisionner(self, qte: int):
        if qte <= 0:
            raise ValueError("La quantité doit être positive")

        self.stock += qte

        # Journalisation dans le fichier mouvements.log
        with open("mouvements.log", "a", encoding="utf-8") as f:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(
                f"[{date}] Approvisionnement : "
                f"{self.reference} (+{qte}) → stock = {self.stock}\n"
            )

    def __str__(self):
        return (
            f"Réf {self.reference} — {self.designation} : "
            f"{self.stock} unités à {self.prix_ht} € HT"
        )
