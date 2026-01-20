#saisir des mois et afficher puis verfier si le jour de la date est invalide
liste1=[1,3,5,7,8,10,12]
liste2=[4,6,9,11]
jour=int(input("entrer le jour: "))
mois=int(input("entrer le mois: "))
if mois in liste1:
    if jour<1 or jour>31:
        print("date invalide")
    else:
        print(f"la date est : {jour}/{mois}")
elif mois in liste2:
    if jour<1 or jour>30:
        print("date invalide")
    else:
        print(f"la date est : {jour}/{mois}")
elif mois==2:
    if jour<1 or jour>28:
        print("date invalide")
    else:
        print(f"la date est : {jour}/{mois}")
else:
    print("date invalide")



