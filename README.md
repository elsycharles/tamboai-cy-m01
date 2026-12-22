# CY-M01 : mon premier système de protection de données

Exercices du module CY-M01 (cybersécurité) de TAMBOai Foundation, Team Kinshasa. Chaque exercice invente une méthode pour protéger un message, puis le retrouver exactement.

> Ces méthodes servent à apprendre. Elles ne doivent pas protéger de vraies données.

## Les exercices

| Tâche | Méthode | Ce qu'elle apporte |
|---|---|---|
| F1-17 | [Exercice 1 : la tresse](cy-m01/exercice-1/README.md) | une autre règle que le décalage, sans clé |

## Organisation du dépôt

- `cy-m01/exercice-N/` : le dossier demandé par l'énoncé pour chaque exercice, avec son code, ses tests et son explication.
- `main` : les versions terminées, marquées par un tag.
- `develop` : le travail fusionné et testé.
- `feature/<tâche>` : une branche par tâche, créée depuis `develop` et fusionnée dans `develop` par une pull request.
- `release/<version>` : la préparation d'une version, fusionnée dans `main` puis dans `develop`.
