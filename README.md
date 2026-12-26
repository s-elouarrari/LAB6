# TP 6 : Dataclasses en Python

## Contenu du dépôt
- `livre.py` : Exercice 1 — Dataclass `Livre` (`frozen=True, slots=True`), `to_json()`, `promo()`, `from_json()`, comparaison par prix.
- `film.py` : Exercice 2 — Dataclass `Film` (`frozen=True, slots=True`), validation `__post_init__`, `to_json()`, `est_classique()`, `from_json()`, tri par note et export des favoris en JSON.
- `test_film.py` : Tests unitaires (`unittest`) couvrant les cas nominaux et les cas limites.

## Exécution
```bash
python livre.py
python film.py
python -m unittest test_film.py