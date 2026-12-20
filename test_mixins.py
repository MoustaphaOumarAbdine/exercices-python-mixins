import contextlib
import io
import json
import unittest

from exercice2_contrat import Contrat
from exercice3_taches import Tâche


def silencieux(fonction, *args):
    """Exécute fonction en capturant ce qu'elle affiche ; retourne (résultat, sortie)."""
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon):
        resultat = fonction(*args)
    return resultat, tampon.getvalue()


class TestContrat(unittest.TestCase):
    def test_to_json_exclut_l_historique(self):
        c = Contrat(1, "Initial")
        silencieux(c.modifier, "Révisé")
        self.assertEqual(c.to_json(), '{"id": 1, "description": "Révisé"}')

    def test_historique_conserve_l_ancien_etat(self):
        c = Contrat(1, "Initial")
        silencieux(c.modifier, "Révisé")
        self.assertEqual(len(c.historique), 1)
        date, etat = c.historique[0]
        self.assertEqual(etat, {"id": 1, "description": "Initial"})

    def test_from_json_aller_retour(self):
        c = Contrat(7, "Texte")
        copie = Contrat.from_json(c.to_json())
        self.assertEqual((copie.id, copie.description), (7, "Texte"))

    def test_journal_affiche(self):
        c = Contrat(1, "Initial")
        _, sortie = silencieux(c.modifier, "Révisé")
        self.assertIn("[Journal]", sortie)
        self.assertIn("Modification du contrat 1", sortie)


class TestTache(unittest.TestCase):
    def test_creation_journalisee(self):
        _, sortie = silencieux(Tâche, "Titre", "Desc")
        self.assertIn("Création", sortie)

    def test_titre_vide_refuse_a_la_creation(self):
        for titre in ("", "   ", None, 42):
            with self.subTest(titre=titre):
                with self.assertRaises(ValueError):
                    silencieux(Tâche, titre, "x")

    def test_titre_vide_refuse_a_la_modification(self):
        t, _ = silencieux(Tâche, "Titre", "Desc")
        with self.assertRaises(ValueError):
            t.titre = ""
        self.assertEqual(t.titre, "Titre")

    def test_historique_apres_mises_a_jour(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        silencieux(t.mettre_a_jour, "v2")
        silencieux(t.mettre_a_jour, "v3")
        self.assertEqual([d for _, d in t.historique], ["v1", "v2"])
        self.assertEqual(t.description, "v3")

    def test_historique_vide_au_depart(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        self.assertEqual(t.historique, [])

    def test_modification_directe_aussi_archivee(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        t.description = "v2"
        self.assertEqual([d for _, d in t.historique], ["v1"])

    def test_historique_est_une_copie(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        t.historique.append("intrus")
        self.assertEqual(t.historique, [])

    def test_mise_a_jour_journalisee(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        _, sortie = silencieux(t.mettre_a_jour, "v2")
        self.assertIn("Mise à jour", sortie)

    def test_afficher_historique(self):
        t, _ = silencieux(Tâche, "Titre", "v1")
        _, vide = silencieux(t.afficher_historique)
        self.assertIn("Aucun historique", vide)
        silencieux(t.mettre_a_jour, "v2")
        _, sortie = silencieux(t.afficher_historique)
        self.assertIn("Version 1", sortie)
        self.assertIn("v1", sortie)

    def test_pas_de_hierarchie_entre_mixins(self):
        from exercice3_taches import (HistoriqueMixin, JournalisationMixin,
                                      ValidationMixin)
        mixins = (ValidationMixin, HistoriqueMixin, JournalisationMixin)
        for m in mixins:
            for autre in mixins:
                if m is not autre:
                    self.assertFalse(issubclass(m, autre))


if __name__ == "__main__":
    unittest.main()
