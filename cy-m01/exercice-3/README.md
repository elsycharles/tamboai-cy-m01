# Exercice 3 : les aiguillages

**Tâche F1-19.** Inventer une méthode paramétrable qui marche sur l'ASCII étendu (256 caractères) et qui permet de gérer une quantité énorme de conversations.

## L'idée

Chaque caractère est un train. Son code, de 0 à 255, s'écrit avec 8 chiffres binaires, et chaque chiffre est une consigne : 0 pour aller à gauche, 1 pour aller à droite. Le train passe 8 aiguillages et arrive dans l'une des 256 gares. Le numéro de cette gare est le caractère protégé.

La clé dit, pour chaque aiguillage, s'il est normal ou inversé. Un aiguillage inversé échange la gauche et la droite.

Voici un petit réseau de 3 aiguillages et 4 gares :

```
                  départ
                    |
               1 : inversé
              /           \
      2 : normal         3 : inversé
       /      \           /      \
   gare 0   gare 1    gare 2   gare 3
```

| Consignes du train | Chemin réel | Arrivée |
|---|---|---|
| gauche, gauche | droite, droite | gare 3 |
| gauche, droite | droite, gauche | gare 2 |
| droite, gauche | gauche, gauche | gare 0 |
| droite, droite | gauche, droite | gare 1 |

## Pourquoi ça marche

Une seule voie mène à chaque gare. Pour déprotéger, je remonte cette voie de la gare au départ. À chaque aiguillage, je vois de quel côté le train est parti et si l'aiguillage était inversé, donc je retrouve la consigne.

Deux trains différents n'arrivent jamais dans la même gare : c'est la règle d'or.

## Deux lettres identiques

Chaque aiguillage bascule après le passage d'un train : s'il était normal, il devient inversé, et le contraire. La même lettre suit donc un autre chemin la fois suivante. Si j'envoie 256 fois la lettre A, elle visite les 256 gares, une fois chacune.

Le récepteur bascule les mêmes aiguillages en remontant, donc les deux réseaux restent identiques.

## Combien de conversations ?

Il y a 1 aiguillage sur la première ligne, puis 2, 4, 8, ... et 128 sur la dernière : 255 en tout. Chacun a 2 positions, ce qui donne **2²⁵⁵ clés**, un nombre de 77 chiffres. Chaque conversation reçoit sa propre clé, tirée au hasard.

On peut aussi garder secrets les 56 derniers chiffres de la clé, et utiliser les 8 premiers comme numéro de conversation.

## Pourquoi un train d'essai ?

Au début, une clé avec un seul aiguillage faux laissait lire 97 % du message. Avant le message, un train d'essai fait donc 2 000 voyages. Chaque fois, il repart avec le numéro de la gare où il vient d'arriver, plus le numéro du voyage.

Un seul aiguillage différent envoie ce train ailleurs, et tout le réseau change peu à peu. Avec une clé presque juste, il reste alors moins de 1 % de caractères justes en moyenne.

- **Pourquoi 2 000 voyages ?** Les aiguillages de la dernière ligne sont les moins fréquentés : ils sont traversés 16 fois en moyenne.
- **Pourquoi ajouter le numéro du voyage ?** Sans lui, le train tournait en rond avec certaines clés et ne mélangeait rien.
- **Deux clés peuvent-elles donner le même réseau ?** Oui, mais au plus 256 clés, une par gare où le train d'essai peut finir. Il reste donc au moins 2²⁴⁷ réseaux différents.

## La différence avec le décalage

Un décalage, même à l'aide d'un mot-clé, ajoute le même nombre à tous les caractères d'une même position. Ici, rien n'avance : chaque caractère suit son propre chemin. Un test vérifie, sur 100 positions, que les 256 caractères ont plus de 100 écarts différents.

## Essayer

```
$ python3 cy-m01/exercice-3/aiguillages.py proteger 2BCDAF9B37822500A45538DDF20028C40D2C2980667CC8D5EF62CF0DD2242E89 "Ça va ?"
DC 78 1C 9B 89 CB CE
$ python3 cy-m01/exercice-3/aiguillages.py deproteger 2BCDAF9B37822500A45538DDF20028C40D2C2980667CC8D5EF62CF0DD2242E89 "DC 78 1C 9B 89 CB CE"
Ça va ?
```

`python3 cy-m01/exercice-3/aiguillages.py nouvelle-cle` tire une nouvelle clé. Le message protégé s'affiche en hexadécimal, car beaucoup des 256 caractères sont invisibles à l'écran.

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-3
```

Un test essaie les 128 réseaux possibles avec 7 aiguillages.

## Limites

- **L'ASCII étendu a 256 caractères.** J'utilise la table Latin-1, qui contient é, è, à et ç, mais pas œ, € ni les émojis : ils sont refusés. Les exercices 4 et 5 acceptent tous les textes.
- **Un message connu trahit le réseau.** Chaque caractère connu montre la position de 8 aiguillages. Avec 200 caractères connus, j'ai pu lire 88 % de la suite.
- **Le même message avec la même clé donne le même résultat.** L'exercice 5 corrige ce point.
