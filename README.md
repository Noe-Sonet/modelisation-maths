# Modélisations mathématiques (BUT3, R5.Real.12)

Noé Sonet, groupe : À COMPLÉTER. Travail individuel.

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

J'ai utilisé Claude (Anthropic) pour ce travail :

- **pour quoi** : proposer des sujets, écrire le code des TP et du projet, rédiger les explications des carnets ;
- **mon choix** : le sujet, le handball ;
- **contrôles présents dans le code** : classement recalculé et comparé à l'officiel, PageRank comparé à networkx, gradient des
  nombres duaux comparé au gradient à la main, descente comparée à BFGS, valeurs des TP comparées aux résultats attendus ;
- **ce que j'ai vérifié moi-même** : À COMPLÉTER.
