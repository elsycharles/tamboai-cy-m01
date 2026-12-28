# Exercice 2 : l'ami et ses sacs de billes

**Tâche F1-23.** Faire répondre la messagerie toute seule à « ça va ? ». Elle écrit sa propre réponse, mot après mot, avec un algorithme de hasard contrôlé, et elle ne récite pas.

## L'idée

Pour choisir un mot, l'ami regarde les deux mots d'avant et pioche une bille dans leur sac. Ce sac contient une bille pour chaque mot qui les a suivis dans les réponses apprises.

Voici un exemple avec deux réponses apprises, « Oui, ça va bien, merci » et « Moi ça va tranquille, et toi ? » :

| Les deux mots d'avant | Les billes du sac |
|---|---|
| (début de la réponse) | `oui,` et `moi` |
| `ça va` | `bien,` et `tranquille,` |
| `va bien,` | `merci` |
| `va tranquille,` | `et` |

S'il pioche `moi` au début, puis `bien,` après `ça va`, il écrit « Moi ça va bien, merci ». Personne n'a écrit cette réponse, et pourtant tous ses mots se suivaient déjà dans les réponses apprises.

La fin est aussi une bille : quand elle sort, la réponse est terminée.

## Le hasard contrôlé

Avec une roulette, la bille retourne dans le sac après chaque tirage. Ici, **je ne la remets pas**. Quand le sac est vide, j'y remets toutes les billes et je mélange.

Le hasard choisit l'ordre, et le sac garantit le compte. Un sac avec 3 « bien », 2 « mieux » et 1 « super » donne toujours ces 6 mots en 6 tirages, dans un ordre imprévisible.

J'ai comparé les deux sur 10 000 tirages, dans les 20 sacs les plus variés. L'écart est la différence entre le nombre de sorties annoncé et le nombre obtenu :

| Le plus grand écart | Roulette | Sac de billes |
|---|---|---|
| En moyenne, sur 8 essais | 116 | 4 |
| Dans le pire essai | 160 | 7 |

Le sac a deux autres avantages : un mot rare finit toujours par sortir, et une réponse finit toujours, car la bille de fin sort forcément.

## Ne pas réciter

L'ami écrit d'abord un brouillon. Il le jette et recommence dans deux cas :

- c'est une réponse apprise, ou un morceau d'une réponse apprise ;
- c'est une de ses 10 dernières réponses.

Sur 6 000 réponses, il a jeté 72 % de ses brouillons, et 27 brouillons ont toujours suffi pour trouver une réponse nouvelle.

## Pourquoi regarder deux mots ?

Avec un seul mot, il écrivait « Je suis à la famille va mieux ». J'ai comparé trois réglages, sur 6 000 réponses :

| Mots regardés | Réponses avec trois mots jamais vus à la suite | Réponses différentes |
|---|---|---|
| 1 | 83 % | 3 877 |
| **2** | **0 %** | **1 840** |
| 3 | 0 % | 107 |

Avec 1 mot, il dit souvent n'importe quoi. Avec 3 mots, il n'a presque plus rien de nouveau à dire. Avec 2 mots, on le comprend et il varie.

## Essayer

Cette commande lui demande dix fois « ça va ? » :

```
python3 ia/exercice-2/ami.py repondre
```

Les réponses changent à chaque lancement. Voici un exemple :

```
Ça va ? – Bien, juste un petit rhume
Ça va ? – Beaucoup de travail, mais ça va mieux, merci
Ça va ? – Moi bien, et toi ?
```

Cette commande compare les proportions annoncées avec 10 000 vrais tirages, après « moi » au début d'une réponse :

```
python3 ia/exercice-2/ami.py tirages "Moi"
```

```
« ça » : annoncé 42,9 %, sorti 42,9 %
« je » : annoncé 28,6 %, sorti 28,6 %
« tranquille, » : annoncé 14,3 %, sorti 14,3 %
« bien, » : annoncé 14,3 %, sorti 14,3 %
```

## Tester

```
python3 -m unittest discover -s ia/exercice-2
```

| Ce qu'il faut prouver | Le test |
|---|---|
| Les réponses varient | Il pose dix fois la question à 100 amis : dix réponses différentes à chaque fois, et aucune n'est récitée. |
| Sur 10 000 tirages, les mots sortent dans les proportions annoncées | Il vérifie que l'écart reste plus petit que le contenu d'un sac, même pendant de vraies réponses. |
| Deux mots jamais vus à la suite ne se suivent jamais | Il compare chaque paire de mots de 3 000 réponses avec les réponses apprises. |

Le test des proportions ne dépend pas de la chance. Avec une roulette, il faudrait accepter une marge, et le test pourrait échouer de temps en temps.

## Les réponses

**À faire avant de rendre l'exercice :** l'énoncé demande au moins 200 réponses de l'équipe, « comme on répond chez vous ». Celles de `reponses.txt` sont seulement des exemples. Pour les remplacer :

1. écrire les réponses de l'équipe dans `reponses.txt`, une par ligne, à la place des exemples ;
2. enlever les vrais noms, les numéros et les adresses, car le dépôt est public ;
3. lancer les tests : ils vérifient qu'il y a 200 réponses différentes.

## Limites

- **Il ne comprend pas ce qu'il dit.** Il peut se contredire, comme « Pas trop, je suis en forme aujourd'hui », ou mal accorder deux morceaux, comme « Je suis un peu de fatigue ».
- **Il répond à une seule question** : « ça va ? ».
- **Il oublie ses dernières réponses** quand on ferme le programme.
- **La dernière bille d'un sac est prévisible**, si on a compté les autres. Ce n'est pas grave pour une messagerie, mais il ne faut pas s'en servir pour un jeu d'argent ou une clé secrète.
