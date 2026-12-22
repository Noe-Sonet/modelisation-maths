"""Lecture des matchs de StarLigue 2024-2025 et calculs de base sur les scores."""

import csv
from pathlib import Path

import numpy as np

DOSSIER = Path(__file__).parent / "data"


def charger_matchs():
    """Renvoie la liste des matchs : (domicile, exterieur, buts_dom, buts_ext)."""
    with open(DOSSIER / "resultats_2024_2025.csv", encoding="utf-8") as fichier:
        return [
            (ligne["domicile"], ligne["exterieur"],
             int(ligne["buts_domicile"]), int(ligne["buts_exterieur"]))
            for ligne in csv.DictReader(fichier)
        ]


def charger_classement_officiel():
    """Renvoie le classement officiel, une ligne (dictionnaire) par équipe."""
    with open(DOSSIER / "classement_officiel.csv", encoding="utf-8") as fichier:
        lignes = list(csv.DictReader(fichier))
    for ligne in lignes:
        for colonne in ligne:
            if colonne != "equipe":
                ligne[colonne] = int(ligne[colonne])
    return lignes


# Les équipes sont toujours rangées dans l'ordre du classement officiel :
# l'indice 0 est donc le champion et l'indice 15 le dernier.
EQUIPES = [ligne["equipe"] for ligne in charger_classement_officiel()]
INDICE = {nom: i for i, nom in enumerate(EQUIPES)}


def en_tableaux(matchs):
    """Transforme la liste de matchs en trois tableaux numpy.

    domicile, exterieur : indices des équipes ; ecart : buts_dom - buts_ext.
    """
    domicile = np.array([INDICE[m[0]] for m in matchs])
    exterieur = np.array([INDICE[m[1]] for m in matchs])
    ecart = np.array([m[2] - m[3] for m in matchs], dtype=float)
    return domicile, exterieur, ecart


def resultat_domicile(ecart):
    """1 si l'équipe à domicile gagne, 0.5 pour un nul, 0 si elle perd."""
    return (np.sign(ecart) + 1) / 2


def points_par_match(domicile, exterieur, ecart):
    """Moyenne de points par match (2 pour une victoire, 1 pour un nul)."""
    n = len(EQUIPES)
    resultat = resultat_domicile(ecart)
    points = (np.bincount(domicile, 2 * resultat, n)
              + np.bincount(exterieur, 2 * (1 - resultat), n))
    joues = np.bincount(domicile, minlength=n) + np.bincount(exterieur, minlength=n)
    return points / np.maximum(joues, 1)


def matrice_des_ecarts(matchs):
    """E[i, j] = écart de buts moyen de i contre j (aller et retour confondus).

    La matrice est antisymétrique : E[j, i] = -E[i, j].
    """
    E = np.zeros((len(EQUIPES), len(EQUIPES)))
    for i, j, ecart in zip(*en_tableaux(matchs)):
        E[i, j] += ecart / 2
        E[j, i] -= ecart / 2
    return E
