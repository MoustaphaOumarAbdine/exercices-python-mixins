# Exercices Python – Mixins

| # | Fichier | Notion |
|---|---------|--------|
| 1 | `exercice1_document.py` | Mixins `Horodatable` et `Validable` |
| 2 | `exercice2_contrat.py` | Mixins `Serializable`, `Historisable`, `Journalisable` |
| 3 | `exercice3_taches.py` | `Tâche` composée de `ValidationMixin`, `HistoriqueMixin`, `JournalisationMixin` |
| – | `test_mixins.py` | Tests `unittest` des exercices 2 et 3 |

## Exécution

```bash
python3 exercice1_document.py
python3 exercice2_contrat.py
python3 exercice3_taches.py
python3 -m unittest -v test_mixins
```
