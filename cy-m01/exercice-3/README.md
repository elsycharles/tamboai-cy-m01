# Exercice 3 : le damier glissant

**Tâche F1-19.** Inventer une méthode paramétrable qui marche sur l'ASCII étendu (256 caractères) et qui permet de gérer une quantité énorme de conversations.

## L'idée

256 = 16 × 16 : je range les 256 caractères sur un damier de 16 lignes et 16 colonnes. Le code d'un caractère s'écrit avec deux chiffres hexadécimaux (0 à 9, puis A à F) : le premier donne la ligne, le second la colonne. `Ç` a le code C7, donc il est sur la ligne C, colonne 7.

La clé dit de combien de cases glisse chaque ligne et chaque colonne. Pour protéger un caractère :

1. j'avance d'autant de cases que sa position dans le message : 0 pour le premier caractère, 1 pour le deuxième, etc. ;
2. je glisse le long de la ligne ;
3. je glisse le long de la colonne où je suis arrivé.

Avec la clé `7C3A19E5B04D826F5E91D3A7604BF28C`, voici le premier caractère de « Ça va ? » :

| Étape | Case |
|---|---|
| `Ç`, en première position | C7 |
| la ligne C glisse de 4 cases | CB |
| la colonne B glisse de 2 cases | EB |

Pour revenir, je fais les étapes à l'envers : la colonne, la ligne, puis la position.

## Pourquoi ça marche

Glisser une ligne ou une colonne déplace les cases sans en perdre aucune : 256 cases arrivent sur 256 cases différentes. À chaque position, un caractère protégé revient donc à un seul caractère.

L'étape 1 cache les répétitions : la lettre A répétée 256 fois donne 256 résultats différents.

## Combien de conversations ?

La clé a 32 chiffres hexadécimaux, donc 16³² = 2¹²⁸ possibilités : environ 340 milliards de milliards de milliards de milliards. Deux clés différentes ne donnent jamais le même damier, car on peut relire la clé dans son damier. Un test le vérifie.

Chaque conversation reçoit sa propre clé, tirée au hasard. On peut aussi garder les 24 premiers chiffres secrets et utiliser les 8 derniers comme numéro de conversation.

## Pourquoi mélanger la clé avant de s'en servir ?

Dans ma première version, chaque chiffre faisait glisser une seule ligne ou une seule colonne. Avec un seul chiffre faux, 94 % du message restait lisible.

Maintenant, la clé fait d'abord 16 tours pendant lesquels chaque chiffre pousse le suivant. Avec un seul chiffre faux, il ne reste en moyenne que 0,4 % de caractères justes. Chaque tour en plus divise aussi par 16 le risque que deux conversations aient presque le même damier.

## Essayer

```
$ python3 cy-m01/exercice-3/damier.py proteger 7C3A19E5B04D826F5E91D3A7604BF28C "Ça va ?"
EB 13 3E 9B C6 11 DA
$ python3 cy-m01/exercice-3/damier.py deproteger 7C3A19E5B04D826F5E91D3A7604BF28C "EB 13 3E 9B C6 11 DA"
Ça va ?
```

`python3 cy-m01/exercice-3/damier.py nouvelle-cle` tire une nouvelle clé. Le message protégé s'affiche en hexadécimal, car beaucoup des 256 caractères sont invisibles à l'écran.

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-3
```

## Limites

- **L'ASCII étendu a 256 caractères.** J'utilise la table Latin-1, qui contient é, è, à et ç, mais pas œ, € ni les émojis : ils sont refusés. Les exercices 4 et 5 acceptent tous les textes.
- **Un message connu trahit la clé.** Si l'attaquant possède un message et sa version protégée, il retrouve les glissements un par un.
- **Le même message avec la même clé donne le même résultat.** L'exercice 5 corrige ce point.
