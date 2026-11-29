
"""
LDP MASTER PREDICTOR
Moteur initial d'analyse sportive
"""

import json
from datetime import datetime


def calculer_probabilites(cote_1, cote_n, cote_2):
    """Convertit les cotes en probabilités normalisées."""

    cotes = [cote_1, cote_n, cote_2]

    if any(c <= 1 for c in cotes):
        raise ValueError("Chaque cote doit être supérieure à 1.")

    probabilites_brutes = [1 / c for c in cotes]
    total = sum(probabilites_brutes)

    return {
        "victoire_domicile": round(
            probabilites_brutes[0] / total * 100, 2
        ),
        "match_nul": round(
            probabilites_brutes[1] / total * 100, 2
        ),
        "victoire_exterieur": round(
            probabilites_brutes[2] / total * 100, 2
        )
    }


def analyser_match(equipe1, equipe2, cote1, cote_nul, cote2):
    probabilites = calculer_probabilites(
        cote1, cote_nul, cote2
    )

    return {
        "application": "LDP MASTER PREDICTOR",
        "match": f"{equipe1} - {equipe2}",
        "probabilites": probabilites,
        "date_analyse": datetime.now().isoformat(),
        "avertissement": "Probabilités indicatives, aucun gain garanti."
    }


if __name__ == "__main__":
    resultat = analyser_match(
        "Equipe domicile",
        "Equipe visiteuse",
        2.00,
        3.20,
        3.80
    )

    print(json.dumps(resultat, indent=4, ensure_ascii=False))
