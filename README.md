# TAMBOai Foundation : exercices CY-M01 et IA-M01

Exercices des modules CY-M01 (cybersécurité) et IA-M01 (intelligence artificielle) de TAMBOai Foundation, Team Kinshasa.

## CY-M01 : protéger un message

Chaque exercice invente une méthode pour protéger un message, puis le retrouver exactement. Chaque méthode corrige une limite de la précédente.

> Ces méthodes servent à apprendre. Elles ne doivent pas protéger de vraies données.

| Tâche | Méthode | Ce qu'elle apporte |
|---|---|---|
| F1-17 | [Exercice 1 : la tresse](cy-m01/exercice-1/README.md) | une autre règle que le décalage, sans clé |
| F1-18 | [Exercice 2 : la comptine](cy-m01/exercice-2/README.md) | une clé, avec 26 milliards de possibilités |
| F1-19 | [Exercice 3 : les aiguillages](cy-m01/exercice-3/README.md) | 256 caractères, et une clé différente pour chaque conversation |
| F1-20 | [Exercice 4 : la fraction à étages](cy-m01/exercice-4/README.md) | une fonction sur les nombres, qui accepte tous les textes |
| F1-21 | [Exercice 5 : les dominos](cy-m01/exercice-5/README.md) | n'importe quels octets, et les modifications sont détectées |

### Différences avec les méthodes du cours

En cours, on a vu l'encodage A = 01, B = 02, puis le décalage : d'un rang, de plusieurs rangs, ou à l'aide d'un mot-clé. Les 5 méthodes fonctionnent autrement :

| Méthode | Ce qui change |
|---|---|
| La tresse | Un décalage avance toutes les lettres du même nombre de rangs. La tresse utilise les 25 écarts possibles en même temps. |
| La comptine | La clé ne fait pas avancer les lettres, elle décide de leur ordre de sortie. Aucune clé ne redonne un décalage. |
| Les aiguillages | Aucun caractère n'avance : chacun suit un chemin, et ce chemin change après chaque caractère. |
| La fraction à étages | La fonction utilise l'inverse 1/x, et un nombre contient 15 octets au lieu d'une seule lettre. |
| Les dominos | Ajouter la clé n'est qu'une opération sur trois. Chaque octet pousse le suivant, donc le résultat dépend de tout le message. |

## IA-M01 : prévoir et écrire un message

Ces programmes apprennent en comptant les mots, sans réseau de neurones ni modèle déjà entraîné.

| Tâche | Programme | Ce qu'il fait |
|---|---|---|
| F1-22 | [Exercice 1 : le clavier et son carnet](ia/exercice-1/README.md) | propose trois mots, et apprend à chaque message envoyé |
| F1-23 | [Exercice 2 : l'ami et ses sacs de billes](ia/exercice-2/README.md) | répond à « ça va ? » avec ses propres phrases, sans réciter |

## Lancer les tests

Il faut Python 3.9 ou une version plus récente, et rien d'autre à installer.

```
python3 lancer_tests.py
```

## Organisation du dépôt

- `cy-m01/exercice-N/` et `ia/exercice-N/` : les dossiers demandés par l'énoncé, avec le code, les tests et l'explication de chaque exercice.
- `main` : les versions terminées, marquées par un tag.
- `develop` : le travail fusionné et testé.
- `feature/<tâche>` : une branche par tâche, créée depuis `develop` et fusionnée dans `develop` par une pull request.
- `release/<version>` : la préparation d'une version, fusionnée dans `main` puis dans `develop`.
