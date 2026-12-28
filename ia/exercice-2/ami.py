# Exercice 2 : l'ami et ses sacs de billes. Il choisit chaque mot d'après les deux mots d'avant.


# Coupe une réponse en mots ; un signe ou un émoji reste collé au mot d'avant, comme « toi ? ».
def decouper(reponse):
    mots = []
    for morceau in (reponse[:1].lower() + reponse[1:]).split():
        if mots and not any(signe.isalnum() for signe in morceau):
            mots[-1] += " " + morceau
        else:
            mots.append(morceau)
    return mots
