# Exercice 5 : les dominos

**Tâche F1-21.** Trouver un principe de protection sur les octets plus avancé qu'une simple addition d'une clé.

## L'idée

Avec une simple addition, chaque octet est protégé tout seul. Ici, chaque octet protégé pousse le suivant, comme des dominos. Pour chaque octet, je fais trois opérations :

1. **ajouter** un chiffre de la clé (modulo 256) ;
2. **combiner** avec le voisin, c'est-à-dire l'octet qui vient d'être protégé (XOR : on compare les deux octets bit par bit) ;
3. **tourner** les 8 bits, d'un nombre de crans donné par le voisin (voisin modulo 8).

La clé change en même temps : chaque chiffre utilisé pousse le chiffre suivant.

Voici le message `AA` avec la clé 1, 2, 3, ... 16. Au départ, le voisin vaut 1, le numéro du passage :

| Octet | Ajouter la clé | Combiner avec le voisin | Tourner | Résultat |
|---|---|---|---|---|
| A = 65 | 65 + 1 = 66 | 66 XOR 1 = 67 | de 1 cran | **134** |
| A = 65 | 65 + 137 = 202 | 202 XOR 134 = 76 | de 6 crans | **19** |

Le deuxième chiffre de la clé est passé de 2 à 2 + 1 + 134 = 137. Deux lettres identiques donnent deux octets différents.

## Les allers-retours

Les dominos tombent de gauche à droite, puis de droite à gauche, deux fois : 4 passages en tout. Chaque octet finit donc par toucher tous les autres, même ceux qui sont avant lui.

J'ai choisi 4 en mesurant l'effet d'un seul octet abîmé sur un message de 100 octets, dans le pire de 6 000 essais :

| Passages | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| Octets faux à l'arrivée | 1 | 46 | 79 | 96 | 96 |

Après 4 passages, on ne gagne plus rien.

## Ce que j'ajoute au message

- **Devant, 16 octets tirés au hasard** : le même message ne donne jamais deux fois le même résultat.
- **Derrière, 8 zéros témoins** : s'ils ne valent plus zéro à l'arrivée, la clé est mauvaise ou le message a été modifié. Il est alors refusé.

## Pourquoi ça marche

Le récepteur connaît la clé et tous les octets protégés, donc aussi chaque voisin. Il fait les trois opérations contraires dans l'ordre contraire : tourner dans l'autre sens, combiner, soustraire. À chaque place, 256 octets différents donnent 256 résultats différents : c'est la règle d'or.

## Comparaison avec l'addition d'une clé

| Situation | Addition d'une clé | Dominos |
|---|---|---|
| Un bit du message change | un seul octet change | la moitié des bits changent |
| Le même message envoyé deux fois | le même résultat | deux résultats différents |
| Un octet modifié en route | un octet faux, sans alerte | le message est refusé |

La clé a 16 octets, soit 2¹²⁸ possibilités.

## Essayer

```
$ python3 cy-m01/exercice-5/dominos.py deproteger 3b9f5c0a7e21d4886fb2134ce95a70d1 6cbc149619e90f7fcdeea424752936c92ea0bd72dfee60939bf14b2998ccf555256899025a037d
Salut Paul 👋
```

Pour protéger un message avec une nouvelle clé :

```
python3 cy-m01/exercice-5/dominos.py nouvelle-cle
python3 cy-m01/exercice-5/dominos.py proteger CLE "Salut Paul 👋"
```

La fonction `proteger` accepte n'importe quels octets : un texte, une photo ou un son.

## Tester

```
python3 -m unittest discover -s cy-m01/exercice-5
```

## Limites

- **C'est une méthode d'apprentissage.** Aucun spécialiste ne l'a attaquée, donc je ne peux pas dire qu'elle est sûre. Pour de vraies données, il faut utiliser une méthode éprouvée comme AES ou ChaCha20.
- **Le message protégé a 24 octets de plus** que le message d'origine.
- **Les deux personnes doivent déjà avoir la même clé.** L'image du cadenas vue en cours répond à ce problème : on distribue le cadenas, jamais la clé.
