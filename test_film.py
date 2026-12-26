from dataclasses import FrozenInstanceError
import json
import unittest
from film import Film, exporter_favoris


class TestFilm(unittest.TestCase):
    def test_creation_et_classique(self):
        f_classique = Film("The Matrix", "Wachowski", 1999, 8.7)
        f_recent = Film("Interstellar", "Christopher Nolan", 2014, 8.6)
        self.assertTrue(f_classique.est_classique())
        self.assertFalse(f_recent.est_classique())

    def test_immuabilite(self):
        f = Film("Inception", "Christopher Nolan", 2010, 8.8)
        with self.assertRaises(FrozenInstanceError):
            f.note = 9.5

    def test_to_json_et_from_json(self):
        f = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)
        chaine = f.to_json()
        f_recharge = Film.from_json(chaine)
        self.assertEqual(f, f_recharge)

    def test_comparaison_par_note(self):
        f1 = Film("Film A", "Réalisateur A", 2005, 6.5)
        f2 = Film("Film B", "Réalisateur B", 2010, 9.0)
        self.assertTrue(f1 < f2)
        self.assertEqual(sorted([f2, f1]), [f1, f2])

    def test_exporter_favoris(self):
        favoris = [
            Film("Matrix", "Wachowski", 1999, 8.7),
            Film("Inception", "Christopher Nolan", 2010, 8.8),
        ]
        res = exporter_favoris(favoris)
        data = json.loads(res)
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["titre"], "Matrix")

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Test", "Réalisateur", 2020, 12.0)
        with self.assertRaises(ValueError):
            Film("Test", "Réalisateur", 2020, -1.0)

    def test_types_invalides(self):
        with self.assertRaises(TypeError):
            Film("Test", "Réalisateur", "2020", 7.0)
        with self.assertRaises(TypeError):
            Film("Test", "Réalisateur", 2020, "huit")

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Film("", "Réalisateur", 2020, 7.0)


if __name__ == "__main__":
    unittest.main()