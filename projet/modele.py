"""Modèle de force : P(i bat j à domicile) = sigmoïde(force_i - force_j + avantage).

C'est une régression logistique (modèle de Bradley-Terry). Le vecteur theta
contient les 16 forces, puis l'avantage du terrain en dernière position.
"""

import numpy as np

import dual
from donnees import EQUIPES, resultat_domicile

N = len(EQUIPES)
REGULARISATION = 0.01


def perte_duale(theta, domicile, exterieur, ecart, regularisation=REGULARISATION):
    """La perte écrite avec des boucles : elle accepte des flottants ou des Dual."""
    total = 0.0
    for i, j, y in zip(domicile, exterieur, resultat_domicile(ecart)):
        z = theta[i] - theta[j] + theta[N]
        total = total + dual.log(1 + dual.exp(z)) - float(y) * z
    penalite = 0.0
    for force in theta[:N]:
        penalite = penalite + force * force
    return total / len(ecart) + regularisation / 2 * penalite


def matrice_du_plan(domicile, exterieur):
    """Une ligne par match : +1 pour l'équipe à domicile, -1 pour l'autre, 1 au bout."""
    X = np.zeros((len(domicile), N + 1))
    lignes = np.arange(len(domicile))
    X[lignes, domicile] = 1
    X[lignes, exterieur] = -1
    X[:, N] = 1
    return X


def sigmoide(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))


def perte(theta, X, y, regularisation=REGULARISATION):
    """La même perte que perte_duale, écrite avec numpy."""
    z = X @ theta
    return (np.logaddexp(0, z) - y * z).mean() + regularisation / 2 * theta[:N] @ theta[:N]


def gradient_numpy(theta, X, y, regularisation=REGULARISATION):
    """Gradient calculé à la main, pour contrôler les duaux et aller plus vite."""
    g = X.T @ (sigmoide(X @ theta) - y) / len(y)
    g[:N] += regularisation * theta[:N]
    return g


def hessienne(theta, X, regularisation=REGULARISATION):
    """Matrice des dérivées secondes : elle donne la courbure, donc le pas maximal."""
    p = sigmoide(X @ theta)
    H = X.T @ (X * (p * (1 - p))[:, None]) / len(p)
    H[range(N), range(N)] += regularisation
    return H


def descente(X, y, pas, iterations, depart=None, regularisation=REGULARISATION):
    """Descente de gradient à pas fixe. Renvoie tout le trajet."""
    theta = np.zeros(N + 1) if depart is None else depart.copy()
    trajet = [theta.copy()]
    for _ in range(iterations):
        theta = theta - pas * gradient_numpy(theta, X, y, regularisation)
        trajet.append(theta.copy())
    return np.array(trajet)


def entrainer(X, y, regularisation=REGULARISATION, iterations=300):
    """Descente au pas 1/L, avec L un majorant de la courbure valable partout.

    p(1 - p) ne dépasse jamais 1/4, donc L = plus grande valeur propre de XᵀX/(4n) + λ.
    """
    L = np.linalg.norm(X, 2) ** 2 / (4 * len(y)) + regularisation
    return descente(X, y, 1 / L, iterations, regularisation=regularisation)[-1]


def ajuster_ecarts(X, ecart, regularisation=REGULARISATION):
    """Variante : prédire l'écart de buts au lieu du vainqueur (moindres carrés)."""
    A = X.T @ X / len(ecart)
    A[range(N), range(N)] += regularisation
    return np.linalg.solve(A, X.T @ ecart / len(ecart))
