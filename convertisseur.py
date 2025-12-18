class Convertisseur:
    # Attribut de classe
    taux_eur_dh = 10.9

    @staticmethod
    def vers_dh(euros: float) -> float:
        return euros * Convertisseur.taux_eur_dh

    @staticmethod
    def vers_eur(dirhams: float) -> float:
        return dirhams / Convertisseur.taux_eur_dh

    @classmethod
    def mettre_a_jour_taux(cls, nv_taux: float):
        if nv_taux <= 0:
            raise ValueError("Le taux doit être strictement positif")
        cls.taux_eur_dh = nv_taux
