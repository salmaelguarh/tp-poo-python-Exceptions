from banque import (
    CompteBancaire,
    SoldeInsuffisantException,
    MontantNegatifException,
    TransactionException,
)

# Test de l'énoncé
try:
    compte = CompteBancaire("Alice", 100)
    compte.afficher()
    compte.retirer(150)
except SoldeInsuffisantException as e:
    print("Erreur:", e)

print("--- Extensions ---")

# Dépôt négatif
try:
    compte.deposer(-20)
except MontantNegatifException as e:
    print("Erreur:", e)

# Retrait négatif
try:
    compte.retirer(-50)
except TransactionException as e:  # attrape toute erreur financière
    print("Erreur:", e)

# Opérations valides
compte.deposer(50)
compte.retirer(30)
compte.afficher()