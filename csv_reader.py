import math
import os


class CsvException(Exception):
    """Classe de base des erreurs d'import CSV."""


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    """Lit un CSV 'id;nom;prix' et renvoie une liste de dictionnaires."""
    if not os.path.isfile(chemin):
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []
    with open(chemin, encoding="utf-8") as f:
        for numero, ligne in enumerate(f, start=1):
            ligne = ligne.strip()
            if not ligne:                      # lignes vides ignorées
                continue

            colonnes = [c.strip() for c in ligne.split(";")]
            if len(colonnes) != 3:
                raise LigneInvalideException(
                    f"Ligne {numero} : 3 colonnes attendues, {len(colonnes)} trouvée(s)."
                )

            id_, nom, prix_txt = colonnes
            if not id_ or not nom:
                raise LigneInvalideException(f"Ligne {numero} : id ou nom vide.")

            try:
                prix = float(prix_txt)
            except ValueError:
                raise LigneInvalideException(
                    f"Ligne {numero} : prix non numérique ('{prix_txt}')."
                ) from None

            if not math.isfinite(prix):
                raise LigneInvalideException(f"Ligne {numero} : prix invalide ('{prix_txt}').")
            if prix <= 0:
                raise PrixNegatifException(
                    f"Ligne {numero} : le prix doit être strictement positif ({prix})."
                )

            articles.append({"id": id_, "nom": nom, "prix": prix})

    return articles