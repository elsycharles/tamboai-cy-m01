# Exercice 1 : le clavier et son carnet

**Tâche F1-22.** Écrire le clavier de la messagerie : après un mot, il propose les trois suites les plus probables avec leur fréquence, et il apprend à chaque message envoyé.

## L'idée

Le clavier tient un carnet, avec une page par mot. Quand un mot en suit un autre, j'ajoute un bâton à ce mot sur la page du mot d'avant, comme on compte les points aux cartes.

Voici la page de « bonne » après trois messages : « Bonne nuit », « Bonne journée » et « Bonne nuit maman ».

| Suite | Bâtons | Fréquence |
|---|---|---|
| nuit | 2 | 2 sur 3, soit 66,7 % |
| journée | 1 | 1 sur 3, soit 33,3 % |

Après « bonne », le clavier propose donc « nuit », puis « journée ».

## Apprendre sans tout relire

J'envoie maintenant « Bonne idée ». Le clavier ajoute un bâton à « idée » sur la page de « bonne ». Il ne relit pas les anciens messages : leurs bâtons sont déjà là.

| Suite | Bâtons | Fréquence |
|---|---|---|
| nuit | 2 | 50 % |
| idée | 1 | 25 % |
| journée | 1 | 25 % |

« idée » passe devant « journée » : à égalité, la suite la plus récente est proposée d'abord.

Le carnet est enregistré dans le fichier `carnet.json`. Au lancement suivant, le clavier le rouvre et continue, sans relire ni les phrases de départ, ni les messages envoyés.

## Deux pages à part

- La page `<début>` contient les mots qui commencent une phrase. Elle sert quand rien n'est encore écrit.
- La page `<tous>` contient tous les mots. Elle sert après un mot jamais vu, ou qui n'a jamais eu de suite.

## Toujours 100 %

Les fréquences sont des fractions exactes. Trois suites à égalité font 1/3 + 1/3 + 1/3 = 1. Avec des pourcentages arrondis, on aurait 33 + 33 + 33 = 99.

## Est-ce qu'il devine bien ?

J'ai caché 20 phrases au clavier et je lui ai appris les autres. Puis j'ai regardé si le vrai mot suivant était dans ses trois propositions. J'ai recommencé 60 fois, avec les phrases d'exemple :

| Situation | Le vrai mot est proposé |
|---|---|
| Après un mot connu | 45 % |
| Après un mot jamais vu, avec la page `<tous>` | 14 % |
| Après un mot jamais vu, avec la page `<début>` | 9 % |
| Dans tous les cas réunis | **42 %** |
| Si on propose toujours les trois mêmes mots | 14 % |

Cette mesure m'a fait choisir la page `<tous>` pour les mots jamais vus.

## Essayer

```
$ python3 ia/exercice-1/clavier.py recommencer
Carnet neuf : les messages envoyés sont oubliés.
$ python3 ia/exercice-1/clavier.py proposer "Bon"
courage : 37,5 %
je : 12,5 %
pour : 12,5 %
$ python3 ia/exercice-1/clavier.py envoyer "Bon match ce soir"
Message envoyé et appris.
$ python3 ia/exercice-1/clavier.py proposer "Bon"
courage : 33,3 %
match : 11,1 %
je : 11,1 %
```

« match » est proposé dès le premier message.

## Tester

```
python3 -m unittest discover -s ia/exercice-1
```

| Ce qu'il faut prouver | Le test |
|---|---|
| Les fréquences des suites d'un mot font toujours 100 % | Il additionne toutes les pages, après chacun de 30 nouveaux messages. |
| Un mot jamais vu ne provoque pas d'erreur | Il essaie des mots inconnus, des émojis, du chinois, un texte vide, etc. |
| Un nouveau message change les propositions | Il le vérifie pour chaque mot du carnet. |
| Rien n'est relu depuis le début | Il compte les lectures du fichier des phrases : une seule pour cinq lancements. |

## Les phrases

**À faire avant de rendre l'exercice :** l'énoncé demande au moins 200 phrases écrites par l'équipe. Celles de `phrases.txt` sont seulement des exemples. Pour les remplacer :

1. écrire les phrases de l'équipe dans `phrases.txt`, une par ligne, à la place des exemples ;
2. enlever les vrais noms, les numéros et les adresses, car le dépôt est public ;
3. lancer `python3 ia/exercice-1/clavier.py recommencer`, puis les tests : ils vérifient qu'il y a 200 phrases différentes.

## Limites

- **Il regarde seulement le dernier mot.** Après « je suis à », il propose la même chose qu'après « merci à ».
- **Avec 200 phrases, il connaît peu de mots.** Les exemples en contiennent 257, et 109 d'entre eux n'ont qu'une seule suite.
- **Le carnet contient des mots de messages privés.** Il doit rester sur l'appareil : `.gitignore` empêche de l'envoyer sur GitHub.
- **`carnet.json` est réécrit en entier à chaque message.** Dans l'application, une base de données changerait seulement les pages touchées.
