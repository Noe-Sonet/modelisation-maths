# Le classement de StarLigue dit-il la vérité ?

Au handball, une victoire vaut 2 points, contre le champion comme contre le dernier. Est-ce juste ?
Le projet confronte le classement 2024-2025 (16 équipes, 240 matchs) aux outils des trois TP.

## Lancer

Depuis la racine du dépôt :

```bash
pip install -r requirements.txt
cd projet
jupyter notebook projet.ipynb
```

L'exécution complète prend moins d'une minute.

## Ce qu'il faut observer

**1. PageRank se laisse piéger (TP2).** Il place Nantes devant Paris et fait gagner quatre places à Dunkerque. Paris n'a perdu
qu'un match et fait deux nuls : tout son score est partagé entre ces trois adversaires. Avec un seul but de plus pour Paris,
Dunkerque passerait de la 9e à la 13e place.

![PageRank](figures/pagerank.png)

**2. Une force apprise par descente de gradient redonne exactement l'ordre des points (TP3).** Le calendrier aller-retour est
équilibré, donc corriger le niveau des adversaires ne change rien. Le carnet le démontre, puis casse cette égalité en retirant des matchs.

**3. La descente a deux seuils (TP3).** Elle cesse de converger à un pas de 10.1 (2/L) et n'explose qu'à 200 (2/λ). Entre les deux,
elle oscille ou devient chaotique sans aucun message d'erreur.

![Bifurcation](figures/bifurcation.png)

**4. Pas de « bête noire » détectable (TP1).** Une fois les forces retirées, les valeurs singulières de la matrice des écarts sont
celles du hasard.

![Spectre](figures/spectre.png)

**5. L'écart de buts prédit mieux que les victoires.** Avec 40 % des matchs vus, il devine 75.0 % des vainqueurs restants, contre
72.1 % pour les points et 67.7 % pour PageRank.

![Prédiction](figures/prediction.png)

**6. Le milieu du tableau tient en partie au hasard.** En rejouant 10 000 saisons, Paris est champion dans 62 % des cas, et Aix finit
n'importe où entre la 5e et la 12e place.

## Mon avis de joueur

Je joue au handball depuis six ans, d'où ce sujet.

- **Dunkerque 9e avec PageRank** : la place me paraît crédible, mais pas la méthode, car presque la moitié du score vient d'un seul match nul.
- **Les bêtes noires** : je n'y crois pas trop, et les données vont dans ce sens, même si une saison ne suffit pas à trancher.
- **L'écart de buts** : pour moi il montre vraiment le niveau. Chez les pros on ne se relâche pas, car le goal-average est important.
- **L'avantage du terrain** : je le ressens quand je joue à domicile. Les supporters aident, même si ça ne fait pas tout (58 % à forces égales).
- **Mes deux surprises** : Paris n'est champion que dans 62 % des saisons rejouées, et une descente avec un pas trop grand donne des
  résultats faux sans aucun message d'erreur.
- **Ce qui m'a le plus surpris** : le PSG n'est champion que dans 62 % des saisons rejouées, et une descente au pas trop grand donne des
  forces fausses sans aucun message d'erreur.

## Fichiers

| Fichier | Rôle |
|---|---|
| `projet.ipynb` | Le carnet principal : expériences, figures, conclusions |
| `donnees.py` | Lecture des matchs, points, matrice des écarts |
| `pagerank.py` | Matrice des votes et puissance itérée |
| `dual.py` | Nombres duaux et gradient automatique |
| `modele.py` | Modèle de force, descente de gradient, hessienne |
| `data/` | Les 240 scores et le classement officiel |

## Données

Page Wikipédia « Championnat de France masculin de handball 2024-2025 », consultée le 22 décembre 2026 (contenu sous licence CC BY-SA). Les points, victoires, nuls et
défaites recalculés sont identiques au classement officiel. Un but manque dans deux matchs (Montpellier-Istres et Paris-Tremblay),
sans changer de vainqueur.

## Limites

- Une seule saison : les écarts entre méthodes sont à confirmer sur d'autres.
- Les matchs n'ont pas de date : la forme du moment est invisible.
- La simulation suppose des forces exactes et constantes, elle est donc trop sûre d'elle.
- Avec deux matchs par paire d'équipes, une petite bête noire resterait invisible.
