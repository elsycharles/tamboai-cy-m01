# CY-M01 : mon premier système de protection de données

Exercices du module CY-M01 (cybersécurité) de TAMBOai Foundation, Team Kinshasa. Chaque exercice invente une méthode pour protéger un message, puis le retrouver exactement.

> Ces méthodes servent à apprendre. Elles ne doivent pas protéger de vraies données.

## Les exercices

Chaque méthode corrige une limite de la précédente.

| Tâche | Méthode | Ce qu'elle apporte |
|---|---|---|
| F1-17 | [Exercice 1 : la tresse](cy-m01/exercice-1/README.md) | une autre règle que le décalage, sans clé |
| F1-18 | [Exercice 2 : le paquet de cartes](cy-m01/exercice-2/README.md) | une clé, avec 456 976 possibilités dès 4 lettres |
| F1-19 | [Exercice 3 : le damier glissant](cy-m01/exercice-3/README.md) | 256 caractères, et une clé différente pour chaque conversation |
| F1-20 | [Exercice 4 : la fraction à étages](cy-m01/exercice-4/README.md) | une fonction sur les nombres, qui accepte tous les textes |
| F1-21 | [Exercice 5 : les dominos](cy-m01/exercice-5/README.md) | n'importe quels octets, et les modifications sont détectées |

## Lancer les tests

Il faut Python 3.9 ou une version plus récente, et rien d'autre à installer.

```
python3 lancer_tests.py
```

## Organisation du dépôt

- `cy-m01/exercice-N/` : le dossier demandé par l'énoncé pour chaque exercice, avec son code, ses tests et son explication.
- `main` : les versions terminées, marquées par un tag.
- `develop` : le travail fusionné et testé.
- `feature/<tâche>` : une branche par tâche, créée depuis `develop` et fusionnée dans `develop` par une pull request.
- `release/<version>` : la préparation d'une version, fusionnée dans `main` puis dans `develop`.
