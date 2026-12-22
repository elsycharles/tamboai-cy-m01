# Exercice 4 : la fraction à étages

**Tâche F1-20.** Proposer une fonction sur les nombres qui protège et déprotège un message : le texte devient des nombres, la fonction et ses paramètres les transforment, puis le chemin inverse redonne le texte.

## La fonction

```
                 1
f(x) = d + -------------
                   1
            a + -------
                 d + x
```

Les paramètres `d` et `a` forment la clé.

Tous les calculs se font **modulo P**, comme sur une horloge qui aurait P heures. P = 2¹²⁷ − 1 est un nombre premier. Sur cette horloge, 1/x est le nombre qui, multiplié par x, donne 1. Par exemple, modulo 29, 1/7 = 25, car 7 × 25 = 175 = 6 × 29 + 1. Par convention, 0 reste 0.

## Un exemple à la main

Modulo 29, avec d = 5 et a = 8, pour la lettre B = 2 :

```
protéger    :  2 --(+5)-->  7 --(1/x)--> 25 --(+8)-->  4 --(1/x)--> 22 --(+5)--> 27
déprotéger  : 27 --(-5)--> 22 --(1/x)-->  4 --(-8)--> 25 --(1/x)-->  7 --(-5)-->  2
```

Ce sont les mêmes nombres, lus dans l'autre sens. Déprotéger, c'est donc utiliser **la même fonction avec −d et −a**.

## Pourquoi ça marche

Ajouter un nombre peut se défaire. Prendre l'inverse aussi : l'inverse de l'inverse redonne le nombre de départ. Chaque étape est réversible, donc deux nombres différents ne donnent jamais le même résultat. C'est la règle d'or.

## Du texte aux nombres

Le texte devient des octets (UTF-8, donc tous les caractères sont acceptés), rangés par groupes de 15. Chaque groupe forme un grand nombre. J'ajoute un 1 devant pour ne pas perdre les zéros du début. En cours, chaque lettre devenait deux chiffres (A = 01) ; ici, 15 octets deviennent un seul nombre.

`d` avance de 1 à chaque nombre : deux morceaux de texte identiques donnent deux résultats différents.

## Pourquoi deux étages ?

Ma première version avait un seul étage : a + 1 / (d + x). Elle respectait la règle d'or, mais la dernière étape du retour était « − d ». En se trompant de 1 sur `d`, on lisait presque tout :

```
RENDEZ-VOUS DEVANT LA GARE   devenait   RENDEZ-VOUS DEUANT LA GARD
```

Maintenant `d` sert aux deux bouts. Une erreur, même de 1, passe dans 1/x et rend tout illisible.

## Combien de clés ?

`d` va de 0 à P − 1 et `a` de 1 à P / 2, ce qui fait environ 1,4 × 10⁷⁶ clés.

`a` s'arrête à la moitié car les clés (d, a) et (d + 2/a, −a) donnent les mêmes résultats, à 3 nombres près. C'est le piège des décalages à gauche et à droite : 50 annoncés, 25 réels. Et sans `a`, les deux étages s'annulent : il ne reste qu'un décalage de 2d.

## La différence avec une droite a·x + b

Avec une droite, deux nombres voisins donnent toujours deux résultats séparés du même écart. Cette régularité aide l'attaquant. Ici, l'écart change à chaque fois.

## Essayer

```
$ python3 cy-m01/exercice-4/fraction.py proteger 5,8 "Bonjour"
102342120815907627979079649092829916534
$ python3 cy-m01/exercice-4/fraction.py deproteger 5,8 "102342120815907627979079649092829916534"
Bonjour
```

`python3 cy-m01/exercice-4/fraction.py nouvelle-cle` tire une vraie clé au hasard. La clé `5,8` sert seulement d'exemple : elle est trop facile à deviner.

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-4
```

Un test essaie toutes les clés possibles modulo 29.

## Limites

- **Deux morceaux connus suffisent à retrouver la clé.** Si l'attaquant connaît 30 octets du message et les deux nombres correspondants, il peut calculer `d` et `a`.
- **Le message prend plus de place** : jusqu'à 39 chiffres pour 15 octets.
- **Le même message avec la même clé donne le même résultat.** L'exercice 5 corrige ce point.
