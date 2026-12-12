import logging

logging.basicConfig(
    filename="reservations.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)
logger = logging.getLogger(__name__)


class ReservationException(Exception):
    def __init__(self, message):
        super().__init__(message)


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client, nb_places):
        try:
            if not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")
        except ReservationException as e:
            logger.warning("Échec (%r, %r) : %s", nom_client, nb_places, e)
            raise

        self.places_reservees += nb_places
        logger.info("Réservation confirmée : %s, %d places", nom_client, nb_places)
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places).")

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")