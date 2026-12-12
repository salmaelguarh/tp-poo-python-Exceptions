import logging
import sys

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)

logging.basicConfig(
    filename="erreurs.log",
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def main(chemin):
    try:
        articles = charger_csv(chemin)
    except FichierIntrouvableException as e:
        logging.error(e)
        print(f"Impossible de lire le fichier. {e}")
        return 1
    except LigneInvalideException as e:
        logging.warning(e)
        print(f"Le fichier contient une ligne mal formée. {e}")
        return 1
    except PrixNegatifException as e:
        logging.warning(e)
        print(f"Un prix est incorrect. {e}")
        return 1
    except CsvException as e:               # filet de sécurité, toujours en dernier
        logging.error(e)
        print(f"Erreur d'import : {e}")
        return 1

    print(f"{len(articles)} article(s) importé(s) :")
    for a in articles:
        print(f"  [{a['id']}] {a['nom']} : {a['prix']:.2f} €")
    return 0


if __name__ == "__main__":
    chemin = sys.argv[1] if len(sys.argv) > 1 else "articles.csv"
    sys.exit(main(chemin))