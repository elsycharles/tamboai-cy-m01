# Exercice 1 : la tresse

**Tâche F1-17.** Inventer une méthode de protection d'un texte alphabétique : protéger puis déprotéger redonne exactement le message.

## L'idée

Je coupe l'alphabet en deux moitiés, puis je les tresse : une lettre de la seconde moitié, une lettre de la première, et ainsi de suite. C'est le geste de quelqu'un qui mélange un paquet de cartes.

Chaque lettre devient celle qui est en dessous d'elle :

```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
N A O B P C Q D R E S F T G U H V I W J X K Y L Z M
```

`BADGE` devient `ANBQP`. Pour revenir, je lis le tableau de bas en haut.

## Pourquoi ça marche

Tresser change seulement l'ordre des 26 lettres : aucune ne disparaît, aucune n'apparaît deux fois. Chaque lettre protégée revient donc à une seule lettre. C'est la règle d'or.

## La différence avec le décalage

Le décalage avance toutes les lettres du même nombre de rangs : si on trouve une lettre, on trouve les 25 autres. La tresse utilise les 25 écarts possibles en même temps : A avance de 13 rangs, B de 25, C de 12, etc.

## Essayer

```
$ python3 cy-m01/exercice-1/tresse.py proteger BADGE
ANBQP
$ python3 cy-m01/exercice-1/tresse.py deproteger ANBQP
BADGE
```

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-1
```

Les tests vérifient les 52 lettres une par une, 1 000 textes au hasard, la règle d'or et les refus.

## Limites

- **Il n'y a pas de clé.** Celui qui connaît la méthode lit tous les messages : c'est le sujet de l'exercice 2.
- **Seules les lettres de A à Z sont acceptées.** Un espace ou un accent est refusé, car il resterait lisible dans le message protégé. L'exercice 3 accepte 256 caractères.
- **Une lettre donne toujours le même résultat.** Dans un long texte, la lettre la plus fréquente se repère. L'exercice 3 corrige ce point.
