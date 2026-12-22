# Exercice 2 : le paquet de cartes

**Tâche F1-18.** Inventer une méthode paramétrable, où la méthode reste fixe et les paramètres la font varier, avec bien plus que les 25 possibilités du décalage.

## L'idée

Je pars d'un paquet de 26 cartes, de A à Z. La clé est un mot. Pour chaque lettre de ce mot, je fais deux gestes :

1. **couper** : je prends autant de cartes que le rang de la lettre (A = 1, B = 2, ... Z = 26) et je les remets sous le paquet ;
2. **tresser** : je mélange les deux moitiés, une carte de chaque, comme dans l'exercice 1.

Avec un petit paquet `ABCDEF` et la lettre B, je coupe 2 cartes et j'obtiens `CDEFAB`. Je tresse `CDE` et `FAB`, ce qui donne `FCADBE`.

Avec la clé `MBOTE` (« bonjour » en lingala), le paquet complet devient :

```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
K E Y P T U V Z Q L F W N B C G M I X D J R H A S O
```

`BADGE` devient `EKPVT`. Pour revenir, on refait le même paquet avec la même clé et on lit le tableau de bas en haut.

## Pourquoi ça marche

Couper et tresser changent seulement l'ordre des cartes. Il y a toujours 26 cartes différentes, donc la règle d'or est respectée avec toutes les clés.

## Combien de possibilités ?

| Longueur de la clé | Nombre de clés |
|---|---|
| 4 lettres | 456 976 |
| 5 lettres | 11 881 376 |
| 8 lettres | 208 827 064 576 |

En cours, on annonçait 50 décalages, mais la gauche et la droite se recouvraient : il n'y en avait que 25. J'ai donc vérifié que mes clés ne font pas double emploi. Un test essaie tous les mots de 1 à 4 lettres : les 475 254 mots donnent 475 254 alphabets différents.

Changer une seule lettre de la clé change le résultat des 26 lettres.

## Les clés refusées

- **Moins de 4 lettres** : il y aurait trop peu de possibilités.
- **Une clé qui ne mélange rien.** Par exemple 18 fois la lettre Z : Z coupe 26 cartes, donc aucune, et 18 tresses de suite remettent le paquet dans l'ordre de départ. C'est l'équivalent du décalage de 26.

## Essayer

```
$ python3 cy-m01/exercice-2/paquet.py proteger MBOTE BADGE
EKPVT
$ python3 cy-m01/exercice-2/paquet.py deproteger MBOTE EKPVT
BADGE
```

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-2
```

## Limites

- **Une lettre donne toujours le même résultat** dans un message. L'exercice 3 corrige ce point.
- **Seules les lettres de A à Z sont acceptées.** L'exercice 3 accepte 256 caractères.
- Avec certaines clés, une lettre retombe sur elle-même. C'est normal dans un vrai mélange, et l'interdire aiderait l'attaquant : la machine Enigma avait cette faiblesse.
