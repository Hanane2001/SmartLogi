from enum import Enum

class StatutColis(str, Enum):
    CREATION = "CREATION"
    COLLECTE = "COLLECTE"
    STOCKAGE = "STOCKAGE"
    TRANSIT = "TRANSIT"
    LIVRAISON = "LIVRAISON"

class PrioriteColis(str, Enum):
    BASSE = "BASSE"
    NORMALE ="NORMALE"
    HAUTE = "HAUTE"