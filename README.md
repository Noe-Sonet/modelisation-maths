# Modélisations mathématiques (BUT3, R5.Real.12)

Noé Sonet. Travail individuel.

| Dossier | Contenu |
|---|---|
| [`tp/`](tp) | Les trois TP : tous les exercices, plus deux essais personnels à la fin de chaque carnet |
| [`projet/`](projet) | Le projet : **le classement de StarLigue (handball) dit-il la vérité ?** |

## Lancer

```bash
pip install -r requirements.txt
jupyter notebook
```

Les carnets sont déjà exécutés : on peut les lire directement sur GitHub. Le projet s'ouvre par
[`projet/projet.ipynb`](projet/projet.ipynb), et son [README](projet/README.md) résume les résultats.

## Usage de l'intelligence artificielle

J'ai choisi le sujet, le handball, parmi plusieurs pistes. J'ai utilisé Claude (Anthropic) pour proposer ces pistes, écrire le
code des TP et du projet, et rédiger les explications des carnets.
Les avis de la partie « Mon avis de joueur » du projet sont les miens.

Les résultats ne reposent pas sur la seule parole de l'assistant, chaque étape est contrôlée :

- le classement est recalculé à partir des 240 matchs et comparé au classement officiel ;
- PageRank est comparé à networkx ;
- le gradient des nombres duaux est comparé au gradient calculé à la main ;
- la descente de gradient est comparée à BFGS (scipy) ;
- les valeurs des TP ont été comparées aux résultats attendus de l'énoncé.

Dernière passe de contrôle, faite avec l'assistant avant le rendu :

- les 240 scores ont été relus sur Wikipédia et comparés un par un au fichier CSV : aucune différence ;
- le carnet du projet a été relancé en entier : mêmes résultats ;
- le score de Dunkerque-Paris (27-27) a été modifié. Que Paris gagne d'un but ou de cinq, Dunkerque tombe à la même 13e place ; si
  Dunkerque gagne, elle monte à la 5e. PageRank ne voit que le vainqueur, jamais l'écart de buts.
