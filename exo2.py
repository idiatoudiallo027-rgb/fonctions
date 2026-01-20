def indic_mass_corporelle(masse,taille):
    imc=masse/taille**2
    print(imc)
    if imc<20:
        print("vous etes en sous poids")
    elif imc>=20 and imc<25:
        print("vous avez un poids normal")
    else:
        print("vous etes en surpoids")
indic_mass_corporelle(50,1.80)

