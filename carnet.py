from contact import Contact

class Carnet:
    def __init__(self):
        # Attribut privé
        self._contacts = []

    def ajouter(self, contact: Contact):
        self._contacts.append(contact)

    def recherche(self, fragment: str):
        fragment = fragment.lower()
        return [
            contact
            for contact in self._contacts
            if fragment in contact.nom.lower()
        ]

    def afficher_tous(self):
        for contact in self._contacts:
            print(f"{contact.nom} | {contact.telephone} | {contact.email}")

    @property
    def nombre_contacts(self) -> int:
        return len(self._contacts)
