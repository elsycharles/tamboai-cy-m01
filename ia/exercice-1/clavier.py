# Exercice 1 : le clavier et son carnet. Chaque mot a sa page, avec un bâton pour chaque mot qui l'a suivi.
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

PHRASES = Path(__file__).with_name("phrases.txt")
CARNET = Path(__file__).with_name("carnet.json")
# Des lettres ou des chiffres ; une apostrophe ou un tiret peut relier deux parties, comme « j'arrive ».
MOT = r"[^\W_]+(?:['-][^\W_]+)*"
# Deux pages à part : les mots qui commencent une phrase, et tous les mots ensemble.
DEBUT, TOUS = "<début>", "<tous>"
PROPOSITIONS = 3


# Coupe un message en phrases, puis chaque phrase en mots, sans majuscules ni ponctuation.
def decouper(message):
    phrases = re.split(r"[.!?…\n]", message.lower().replace("’", "'"))
    return [re.findall(MOT, phrase) for phrase in phrases]


# Ajoute un bâton à un mot ; il repasse en dernier sur la page, donc le dernier est toujours le plus récent.
def noter(carnet, page, mot):
    batons = carnet.setdefault(page, {})
    batons[mot] = batons.pop(mot, 0) + 1


# Apprend un message : seules les pages de ses mots changent, les anciens messages ne sont pas relus.
def apprendre(carnet, message):
    for mots in decouper(message):
        for avant, mot in zip([DEBUT] + mots, mots):
            noter(carnet, avant, mot)
            noter(carnet, TOUS, mot)


# Donne la fréquence de chaque suite d'un mot, en fractions exactes : leur total fait toujours 1, soit 100 %.
def frequences(carnet, mot):
    # Un mot jamais vu n'a pas de page : on prend celle de tous les mots.
    batons = carnet.get(mot) or carnet.get(TOUS, {})
    total = sum(batons.values())
    return {suite: Fraction(nombre, total) for suite, nombre in batons.items()}


# Propose les trois suites les plus fréquentes du dernier mot ; à égalité, la plus récente passe devant.
def proposer(carnet, texte):
    dernier = ([DEBUT] + decouper(texte)[-1])[-1]
    suites = reversed(frequences(carnet, dernier).items())
    return sorted(suites, key=lambda suite: suite[1], reverse=True)[:PROPOSITIONS]


# Lit les phrases de départ, une par ligne, sans les lignes vides ni celles qui commencent par #.
def lire_phrases(fichier=PHRASES):
    lignes = [ligne.strip() for ligne in fichier.read_text(encoding="utf-8").splitlines()]
    return [ligne for ligne in lignes if ligne and not ligne.startswith("#")]


# Remplit un carnet neuf avec une liste de messages.
def carnet_neuf(messages):
    carnet = {}
    for message in messages:
        apprendre(carnet, message)
    return carnet


def enregistrer(carnet, fichier=CARNET):
    fichier.write_text(json.dumps(carnet, ensure_ascii=False, indent=1), encoding="utf-8")


# Rouvre le carnet enregistré ; les phrases de départ sont lues une seule fois, au tout premier lancement.
def ouvrir(fichier=CARNET):
    if not fichier.exists():
        enregistrer(carnet_neuf(lire_phrases()), fichier)
    return json.loads(fichier.read_text(encoding="utf-8"))


# Exemple : python3 clavier.py proposer "Bonne"
def main(arguments, fichier=CARNET):
    try:
        if len(arguments) == 2 and arguments[0] == "proposer":
            for suite, frequence in proposer(ouvrir(fichier), arguments[1]):
                print(f"{suite} : {float(100 * frequence):.1f} %".replace(".", ","))
        elif len(arguments) == 2 and arguments[0] == "envoyer":
            carnet = ouvrir(fichier)
            apprendre(carnet, arguments[1])
            enregistrer(carnet, fichier)
            print("Message envoyé et appris.")
        elif arguments == ["recommencer"]:
            enregistrer(carnet_neuf(lire_phrases()), fichier)
            print("Carnet neuf : les messages envoyés sont oubliés.")
        else:
            sys.exit("Usage : python3 clavier.py proposer TEXTE | envoyer MESSAGE | recommencer")
    except json.JSONDecodeError:
        sys.exit("Erreur : le carnet est abîmé. Pour repartir des phrases : python3 clavier.py recommencer")


if __name__ == "__main__":
    main(sys.argv[1:])
