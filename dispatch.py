import math

# DONNÉES FICTIVES : 5 ambulances et 10 appels d'urgence sur une carte 2D (10x10)
ambulances_initiales = [
    {"id": "AMB-01", "x": 2.0, "y": 3.0, "temps_attente": 0.0, "missions": 0},
    {"id": "AMB-02", "x": 8.0, "y": 1.5, "temps_attente": 0.0, "missions": 0},
    {"id": "AMB-03", "x": 5.0, "y": 7.0, "temps_attente": 0.0, "missions": 0},
    {"id": "AMB-04", "x": 1.5, "y": 8.5, "temps_attente": 0.0, "missions": 0},
    {"id": "AMB-05", "x": 9.0, "y": 8.0, "temps_attente": 0.0, "missions": 0},
]

# Gravité : 1 = Critique (Urgence vitale), 2 = Urgent, 3 = Standard
appels_urgence = [
    {"id": "APPEL-01", "x": 3.0, "y": 4.0, "gravite": 1},
    {"id": "APPEL-02", "x": 7.0, "y": 2.0, "gravite": 2},
    {"id": "APPEL-03", "x": 6.0, "y": 8.0, "gravite": 1},
    {"id": "APPEL-04", "x": 2.0, "y": 8.0, "gravite": 3},
    {"id": "APPEL-05", "x": 9.0, "y": 7.0, "gravite": 1},
    {"id": "APPEL-06", "x": 4.0, "y": 2.0, "gravite": 2},
    {"id": "APPEL-07", "x": 8.0, "y": 5.0, "gravite": 1},
    {"id": "APPEL-08", "x": 1.0, "y": 5.0, "gravite": 3},
    {"id": "APPEL-09", "x": 5.0, "y": 5.0, "gravite": 2},
    {"id": "APPEL-10", "x": 7.5, "y": 9.0, "gravite": 1},
]

TEMPS_PRISE_EN_CHARGE_MIN = 10.0  # Durée moyenne d'intervention sur place (minutes)


def calculer_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calcule la distance euclidienne (en km fictifs) entre deux coordonnées."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def executer_dispatch(ambulances: list, appels: list) -> list:
    """
    Affecte chaque appel d'urgence à l'ambulance optimale selon :
    1. La priorité médicale (gravité 1 en premier)
    2. Le délai estimé le plus court (distance + temps d'attente actuel)
    """
    # Tri des appels par gravité croissante (1 = Critique -> 3 = Standard)
    appels_tries = sorted(appels, key=lambda a: a["gravite"])
    affectations = []

    for appel in appels_tries:
        meilleure_amb = None
        meilleur_delai = float("inf")
        distance_retenue = 0.0

        for amb in ambulances:
            distance = calculer_distance(amb["x"], amb["y"], appel["x"], appel["y"])
            # Estimation : 1 km = 1 minute + temps d'occupation éventuel
            delai_estime = distance + amb["temps_attente"]

            if delai_estime < meilleur_delai:
                meilleur_delai = delai_estime
                meilleure_amb = amb
                distance_retenue = distance

        affectations.append({
            "appel_id": appel["id"],
            "gravite": appel["gravite"],
            "ambulance_id": meilleure_amb["id"],
            "pos_depart_amb": (meilleure_amb["x"], meilleure_amb["y"]),
            "pos_appel": (appel["x"], appel["y"]),
            "distance_km": round(distance_retenue, 2),
            "delai_min": round(meilleur_delai, 1),
        })

        # Mise à jour dynamique de la position et de la disponibilité de l'ambulance
        meilleure_amb["x"] = appel["x"]
        meilleure_amb["y"] = appel["y"]
        meilleure_amb["temps_attente"] += distance_retenue + TEMPS_PRISE_EN_CHARGE_MIN
        meilleure_amb["missions"] += 1

    return affectations


if __name__ == "__main__":
    resultats = executer_dispatch(ambulances_initiales, appels_urgence)

    print("=" * 72)
    print("   MOTEUR DE DISPATCH D'URGENCE (ING-01) — RÉSULTATS D'AFFECTATION")
    print("=" * 72)
    for r in resultats:
        print(
            f"{r['appel_id']} [Gravité {r['gravite']}] -> {r['ambulance_id']} | "
            f"Distance : {r['distance_km']:>4} km | Délai estimé : {r['delai_min']:>4} min"
        )

    print("\n--- Bilan par ambulance ---")
    for amb in ambulances_initiales:
        print(f"{amb['id']} : {amb['missions']} mission(s) | Position finale : ({amb['x']}, {amb['y']})")