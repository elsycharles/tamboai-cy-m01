# Exercice 2 : la comptine

**Tâche F1-18.** Inventer une méthode paramétrable, où la méthode reste fixe et les paramètres la font varier, avec bien plus que les 25 possibilités du décalage.

## L'idée

Pour désigner quelqu'un, les enfants se mettent en cercle et récitent une comptine : celui sur qui elle s'arrête sort du cercle. Je fais pareil avec les 26 lettres. La clé est le nombre jusqu'auquel je compte.

Voici un exemple avec 6 lettres et la clé 5. Après chaque sortie, je recommence à compter à partir de la lettre suivante :

| Je compte 1, 2, 3, 4, 5 sur | Lettre qui sort |
|---|---|
| A B C D **E** | E |
| F A B C **D** | D |
| F A B C **F** | F |
| A B C A **B** | B |
| C A C A **C** | C |
| A A A A **A** | A |

A devient la première lettre sortie, B la deuxième, etc. : `ABCDEF` devient `EDFBCA`.

Avec les 26 lettres et la clé 243 (l'indicatif téléphonique de la RD Congo) :

```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
I A D R S G K C P W Z F N E L M T Q X O Y J B V H U
```

`BADGE` devient `AIRKS`. Pour revenir, on refait la même comptine et on lit le tableau de bas en haut.

## Pourquoi ça marche

Chaque lettre sort du cercle une seule fois. L'ordre de sortie contient donc 26 lettres différentes : c'est la règle d'or.

## Combien de possibilités ?

Il y a **26 771 144 399 clés**, au lieu de 25 décalages.

Avec 26 lettres dans le cercle, compter jusqu'à 27 revient à compter jusqu'à 1. Avec 25 lettres, c'est 26 qui revient à 1, et ainsi de suite. Deux clés donnent donc le même ordre seulement si leur différence se divise par 26, par 25, par 24, ... et par 2. Le plus petit nombre qui convient est 26 771 144 400 : avant lui, aucun ordre de sortie ne se répète.

Deux sortes de clés sont refusées :

- **la clé 1**, car les lettres sortiraient dans l'ordre de départ ;
- **les clés plus grandes que 26 771 144 400**, car elles répètent les premières, comme un décalage de 30 qui revient à un décalage de 4.

## La différence avec le décalage

La clé est un nombre, comme le pas d'un décalage, mais elle ne fait pas avancer les lettres : elle décide de leur ordre de sortie.

**Aucune clé ne redonne un décalage.** Pour décaler l'alphabet, chaque lettre devrait sortir juste après la précédente. Il faudrait donc compter 1 à chaque tour, avec 25 lettres, puis 24, ... puis 2. Seule la clé 1 y arrive, et elle ne change rien.

## Essayer

```
$ python3 cy-m01/exercice-2/comptine.py proteger 243 BADGE
AIRKS
$ python3 cy-m01/exercice-2/comptine.py deproteger 243 AIRKS
BADGE
```

`python3 cy-m01/exercice-2/comptine.py nouvelle-cle` tire une clé au hasard. C'est le meilleur choix : avec une petite clé, comme 2, les premières lettres se devinent (B, D, F, H...).

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-2
```

Un test essaie toutes les clés possibles sur un cercle de 10 lettres.

## Limites

- **Un ordinateur peut essayer toutes les clés.** 26 milliards, c'est impossible à la main, mais pas pour une machine. L'exercice 3 va beaucoup plus loin.
- **Une lettre donne toujours le même résultat** dans un message. L'exercice 3 corrige ce point.
- **Seules les lettres de A à Z sont acceptées.** L'exercice 3 accepte 256 caractères.
- **Une lettre peut retomber sur elle-même.** Cela arrive à une lettre sur 26 en moyenne, comme dans tout vrai mélange.
