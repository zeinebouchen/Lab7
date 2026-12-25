import csv
import io
import json
import xml.etree.ElementTree as ET
from datetime import datetime


class Horodatable:
    def horodatage(self):
        return datetime.now().strftime("%d/%m/%Y %H:%M:%S")


class Serializable:
    def to_dict(self):
        # l'historique n'est pas exporté
        return {k: v for k, v in vars(self).items() if k != "historique"}

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Exportable(Serializable):
    def to_csv(self):
        sortie = io.StringIO()
        donnees = self.to_dict()
        writer = csv.DictWriter(sortie, fieldnames=donnees, lineterminator="\n")
        writer.writeheader()
        writer.writerow(donnees)
        return sortie.getvalue()

    def to_xml(self):
        racine = ET.Element(type(self).__name__.lower())
        for cle, valeur in self.to_dict().items():
            ET.SubElement(racine, cle).text = str(valeur)
        return ET.tostring(racine, encoding="unicode")


class Historisable(Horodatable):
    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        etat = self.to_dict()  # fourni par Serializable
        self.historique.append((self.horodatage(), etat))


class Journalisable(Horodatable):
    def journaliser(self, message):
        print(f"[Journal] {self.horodatage()}: {message}")


class ObjetMetier(Exportable, Historisable, Journalisable):
    def __init__(self, id):
        super().__init__()
        self.id = id


class Contrat(ObjetMetier):
    def __init__(self, id, description):
        super().__init__(id)
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


class Tache(ObjetMetier):
    def __init__(self, id, titre, terminee=False):
        super().__init__(id)
        self.titre = titre
        self.terminee = terminee

    def terminer(self):
        self.journaliser(f"Fin de la tâche {self.id}")
        self.enregistrer_etat()
        self.terminee = True


if __name__ == "__main__":
    c = Contrat(15, "Contrat de stage")
    c.modifier("Contrat de stage prolongé")
    print(c.to_json())
    print(c.to_csv(), end="")
    print(c.to_xml())
    print(c.historique[0][1])
    print(Contrat.from_json(c.to_json()).description)

    t = Tache(2, "Préparer le rapport")
    t.terminer()
    print(t.to_json())