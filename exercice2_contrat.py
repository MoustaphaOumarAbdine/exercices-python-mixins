import json
from datetime import datetime


def _etat_public(objet):
    """Attributs « métier » d'un objet : ceux qui ne commencent pas par « _ »."""
    return {k: v for k, v in vars(objet).items() if not k.startswith("_")}


class Serializable:
    def to_json(self):
        # ensure_ascii=False : « Révisé » reste lisible (et non « R\u00e9vis\u00e9 »)
        return json.dumps(_etat_public(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


class Historisable:
    def __init__(self):
        # Attribut « interne » : exclu de la sérialisation et des instantanés
        self._historique = []

    @property
    def historique(self):
        return self._historique

    def enregistrer_etat(self):
        self._historique.append((datetime.now(), _etat_public(self)))


class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc


if __name__ == "__main__":
    c = Contrat(1, "Initial")
    c.modifier("Révisé")
    print(c.to_json())
