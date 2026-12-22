"""Nombres duaux du TP3, complétés par la division et le logarithme."""

import math

import numpy as np


class Dual:
    """Un nombre a + b·ε avec ε² = 0 : b porte la dérivée."""

    def __init__(self, valeur, derivee=0.0):
        self.valeur = valeur
        self.derivee = derivee

    @staticmethod
    def promouvoir(autre):
        return autre if isinstance(autre, Dual) else Dual(autre)

    def __add__(self, autre):
        autre = Dual.promouvoir(autre)
        return Dual(self.valeur + autre.valeur, self.derivee + autre.derivee)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.valeur, -self.derivee)

    def __sub__(self, autre):
        return self + (-Dual.promouvoir(autre))

    def __rsub__(self, autre):
        return Dual.promouvoir(autre) - self

    def __mul__(self, autre):
        autre = Dual.promouvoir(autre)
        return Dual(self.valeur * autre.valeur,
                    self.derivee * autre.valeur + self.valeur * autre.derivee)

    __rmul__ = __mul__

    def __truediv__(self, autre):
        autre = Dual.promouvoir(autre)
        return Dual(self.valeur / autre.valeur,
                    (self.derivee * autre.valeur - self.valeur * autre.derivee)
                    / autre.valeur ** 2)

    def __rtruediv__(self, autre):
        return Dual.promouvoir(autre) / self

    def __repr__(self):
        return f"{self.valeur} + {self.derivee}·ε"


def exp(u):
    if isinstance(u, Dual):
        return Dual(math.exp(u.valeur), math.exp(u.valeur) * u.derivee)
    return math.exp(u)


def log(u):
    if isinstance(u, Dual):
        return Dual(math.log(u.valeur), u.derivee / u.valeur)
    return math.log(u)


def gradient(fonction, point):
    """Gradient exact : une évaluation duale de la fonction par variable."""
    point = np.asarray(point, dtype=float)
    resultat = np.zeros_like(point)
    for i in range(point.size):
        duaux = [Dual(valeur, 1.0 if j == i else 0.0)
                 for j, valeur in enumerate(point)]
        resultat[i] = fonction(duaux).derivee
    return resultat
