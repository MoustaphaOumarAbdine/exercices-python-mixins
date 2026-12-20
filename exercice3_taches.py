from datetime import datetime


class ValidationMixin:
    """Garantit que le titre est toujours renseigné et non vide (à la création
    comme à chaque modification)."""

    def __setattr__(self, nom, valeur):
        if nom == "titre":
            if not isinstance(valeur, str) or not valeur.strip():
                raise ValueError("Titre manquant ou vide")
        super().__setattr__(nom, valeur)


class HistoriqueMixin:
    """Conserve chaque version antérieure de la description."""

    def __setattr__(self, nom, valeur):
        if nom == "description" and "description" in self.__dict__:
            self.__dict__.setdefault("_versions", []).append(
                (datetime.now(), self.__dict__["description"])
            )
        super().__setattr__(nom, valeur)

    @property
    def historique(self):
        """Copie de la liste des versions antérieures : [(date, description), ...]."""
        return list(self.__dict__.get("_versions", []))

    def afficher_historique(self):
        versions = self.historique
        if not versions:
            print("Aucun historique.")
            return
        for numero, (date, description) in enumerate(versions, start=1):
            print(f"Version {numero} ({date:%Y-%m-%d %H:%M:%S}) : {description}")


class JournalisationMixin:
    """Affiche dans la console une trace des actions effectuées."""

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Tâche(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Tâche composée à partir de trois mixins (aucune hiérarchie entre eux)."""

    def __init__(self, titre, description=""):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.journaliser(f"Création de la tâche « {self.titre} »")

    def mettre_a_jour(self, description):
        self.journaliser(f"Mise à jour de la tâche « {self.titre} »")
        self.description = description  # l'ancienne version est archivée automatiquement


Tache = Tâche  # alias sans accent


if __name__ == "__main__":
    t = Tâche("Préparer la démo", "Version 1 du plan")
    t.mettre_a_jour("Version 2 du plan")
    t.mettre_a_jour("Version 3 du plan")
    t.afficher_historique()

    try:
        t.titre = "   "
    except ValueError as e:
        print("Erreur:", e)
