"""PageRank appliqué au championnat : le perdant « vote » pour son vainqueur."""

import numpy as np

from donnees import EQUIPES, en_tableaux


def matrice_des_votes(matchs, poids="victoire"):
    """W[i, j] = poids total des votes de l'équipe i pour l'équipe j.

    "victoire" : le perdant donne 1 voix, un nul donne 0.5 voix dans chaque sens.
    "buts"     : chaque équipe vote pour l'autre selon les buts qu'elle encaisse.
    """
    W = np.zeros((len(EQUIPES), len(EQUIPES)))
    for (_, _, buts_dom, buts_ext), dom, ext in zip(matchs, *en_tableaux(matchs)[:2]):
        if poids == "buts":
            W[dom, ext] += buts_ext
            W[ext, dom] += buts_dom
        elif buts_dom > buts_ext:
            W[ext, dom] += 1
        elif buts_dom < buts_ext:
            W[dom, ext] += 1
        else:
            W[dom, ext] += 0.5
            W[ext, dom] += 0.5
    return W


def matrice_de_transition(W):
    """Divise chaque ligne par sa somme ; une équipe invaincue vote pour toutes."""
    n = W.shape[0]
    sommes = W.sum(axis=1, keepdims=True)
    return np.divide(W, sommes, out=np.full_like(W, 1 / n), where=sommes > 0)


def pagerank(P, amortissement=0.85, tolerance=1e-12, iterations=10000):
    """Méthode de la puissance itérée. Renvoie (scores, nombre d'itérations)."""
    n = P.shape[0]
    v = np.ones(n) / n
    for k in range(1, iterations + 1):
        suivant = amortissement * (v @ P) + (1 - amortissement) / n
        if np.abs(suivant - v).max() < tolerance:
            return suivant, k
        v = suivant
    return v, iterations
