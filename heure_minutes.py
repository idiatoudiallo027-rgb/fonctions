#ecrire un programme qui permet d'afficher l'heure et ajoute +1 a la minutes chaque fois qu'on execute le programme
heure=int(input("entrer l'heure : "))
minute=int(input("entrer le minute : "))
minute=minute +1
if minute==60:
    minute=0
    heure=heure+1
    if heure==24:
        heure=0
print(f"l'heure est : {heure}h{minute}min")