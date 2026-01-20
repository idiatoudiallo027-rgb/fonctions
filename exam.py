import random

# Générer deux nombres entre 1 et 10
"""a = random.randint(1, 3)
b = random.randint(1, 3)

# Calculer la somme
somme = a + b

# Afficher les nombres (optionnel si tu veux montrer les nombres)
# print(a, b)

# Demander à l'utilisateur de deviner la somme
while True:
    choix = int(input("Devine la somme des deux nombres (entre 1 et 20) : "))

    if choix == somme:
        print("Bravo ! 🎉")
        break
    else:
        print("Incorrect, réessaye !")"""

n=random.randint(1,10) #1
m=random.randint(1,10) #1
nb=int(input("devinez la somme des nombres choisis par le programme:")) #0.5
while nb==n+m:#1.5
    print("BRAVO!") #1
nb = int(input("devinez la somme des nombres choisis par le programme:")) #0.5