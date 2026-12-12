from reservation import Evenement, ReservationException

try:
    event = Evenement("Concert", 5)
    event.reserver("", 2)
except ReservationException as e:
    print("Erreur:", e)

print("--- Autres cas ---")

event = Evenement("Concert", 5)
tentatives = [
    ("Ali", 0),     # nombre invalide
    ("Ali", 3),     # OK (3/5)
    ("Sara", 3),    # dépasse la capacité (3 + 3 > 5)
    ("Sara", 2),    # OK (5/5)
]

for nom, nb in tentatives:
    try:
        event.reserver(nom, nb)
    except ReservationException as e:
        print("Erreur:", e)

event.afficher()