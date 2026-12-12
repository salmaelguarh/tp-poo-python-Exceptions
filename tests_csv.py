import os
import tempfile
import unittest

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)

    def ecrire(self, contenu):
        chemin = os.path.join(self.dossier.name, "test.csv")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(contenu)
        return chemin

    def test_csv_valide(self):
        chemin = self.ecrire("1;Clavier;49.99\n\n2;Souris;19.9\n3;Écran;159\n")
        articles = charger_csv(chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0], {"id": "1", "nom": "Clavier", "prix": 49.99})

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("n_existe_pas.csv")

    def test_prix_texte(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.ecrire("1;Clavier;abc\n"))

    def test_prix_negatif(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.ecrire("1;Clavier;-5\n"))

    def test_prix_zero(self):
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.ecrire("1;Clavier;0\n"))

    def test_colonne_manquante(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.ecrire("1;Clavier\n"))

    def test_colonne_en_trop(self):
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.ecrire("1;Clavier;10;extra\n"))

    def test_hierarchie(self):
        with self.assertRaises(CsvException):
            charger_csv("n_existe_pas.csv")


if __name__ == "__main__":
    unittest.main()