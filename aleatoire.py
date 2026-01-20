import random
choix_ordi=random.choice (["pierre", "feuille", "ciseaux"])
choix_joueur=input("Choisissez pierre, feuille ou ciseaux: ")
if choix_joueur=="pierre":
    if choix_ordi=="pierre":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("Egalite!")
    elif choix_ordi=="feuille":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("Vous avez perdu!")
    else:
        print(f"le choix de l'ordi est {choix_ordi}")
        print("Vous avez gagne!")
elif choix_joueur=="feuille":
    if choix_ordi=="ciseau":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("vous avez predu!")
    elif choix_ordi=="pierre":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("vous avez gagne!")
    else:
        print(f"le choix de l'ordi est {choix_ordi}")
        print("egalite! rejouer")
elif choix_joueur=="ciseaux":
    if choix_ordi=="pierre":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("vous avez perdu!")
    elif choix_ordi=="feuille":
        print(f"le choix de l'ordi est {choix_ordi}")
        print("vous avez gagne!")
    else:
        print(f"le choix de l'ordi est {choix_ordi}")
        print("egalite!, rejouer")





