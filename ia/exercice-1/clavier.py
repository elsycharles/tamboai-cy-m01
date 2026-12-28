# Exercice 1 : le clavier et son carnet. Chaque mot a sa page, avec un bâton pour chaque mot qui l'a suivi.
import re

# Des lettres ou des chiffres ; une apostrophe ou un tiret peut relier deux parties, comme « j'arrive ».
MOT = r"[^\W_]+(?:['-][^\W_]+)*"


# Coupe un message en phrases, puis chaque phrase en mots, sans majuscules ni ponctuation.
def decouper(message):
    phrases = re.split(r"[.!?…\n]", message.lower().replace("’", "'"))
    return [re.findall(MOT, phrase) for phrase in phrases]
