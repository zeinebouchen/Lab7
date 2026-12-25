from datetime import datetime


class ValidationMixin:
    # appelé à chaque affectation, donc le titre reste toujours valide
    def __setattr__(self, nom, valeur):
        if nom == "titre" and (not isinstance(valeur, str) or not valeur.strip()):
            raise ValueError("Le titre est obligatoire")
        super().__setattr__(nom, valeur)


class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_version(self, ancienne_valeur):
        # une chaîne est immuable : le module copy n'est pas nécessaire
        self.historique.append((datetime.now(), ancienne_valeur))


class JournalisationMixin:
    def journaliser(self, action):
        print(f"[Journal] {datetime.now():%d/%m/%Y %H:%M:%S} : {action}")


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        super().__init__()
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, description):
        self.enregistrer_version(self.description)
        self.description = description
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'")

    def afficher_historique(self):
        if not self.historique:
            print("Aucune ancienne version.")
        for numero, (date, texte) in enumerate(self.historique, start=1):
            print(f"Version {numero} (remplacée le {date:%d/%m/%Y %H:%M:%S}) : {texte}")


if __name__ == "__main__":
    t = Tâche("Projet Python", "Analyse du projet")
    t.mettre_a_jour("Écriture  du code")
    t.mettre_a_jour("test et conclusion")
    t.afficher_historique()

    try:
        Tâche("", "Sans titre")
    except ValueError as e:
        print(f"Erreur : {e}")