# Exercice 3 : les aiguillages. Chaque caractère est un train qui passe 8 aiguillages et arrive dans une gare.


# Envoie un train du départ à une gare : l'aiguillage n mène à la place 2n (à gauche) ou 2n + 1 (à droite).
def voyager(reseau, consignes):
    place = 1
    while place < len(reseau):
        # 0 = gauche, 1 = droite ; un aiguillage inversé (1) échange les deux.
        sens = consignes % 2 ^ reseau[place]
        consignes //= 2
        # L'aiguillage bascule derrière le train.
        reseau[place] ^= 1
        place = 2 * place + sens
    return place - len(reseau)
