from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable(ABC):
    @property
    @abstractmethod
    def champs_obligatoires(self):
        """Noms des attributs qui ne doivent pas être vides."""

    def valider(self):
        for champ in self.champs_obligatoires:
            if not getattr(self, champ, None):
                raise ValueError(f"{champ.capitalize()} manquant")
        print("Validation OK")


class Serializable(ABC):
    @abstractmethod
    def to_dict(self):
        """Retourne les données à sérialiser."""

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class Historisable:
    def __init__(self):
        self.historique = []

    def historiser(self, action):
        self.historique.append((datetime.now(), action))


class Document(Horodatable, Validable, Serializable, Historisable):
    champs_obligatoires = ("titre",)

    def __init__(self, titre, contenu):
        super().__init__()  # initialise l'historique
        self.titre = titre
        self.contenu = contenu

    def to_dict(self):
        return {"titre": self.titre, "contenu": self.contenu}

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.historiser("sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")


if __name__ == "__main__":
    doc = Document("Rapport_Pentesting", "Résultats des tests de sécurité")
    doc.sauvegarder()
    print(doc.to_json())
    print([action for _, action in doc.historique])

    try:
        Document("", "Texte").sauvegarder()
    except ValueError as e:
        print(f"Erreur : {e}")