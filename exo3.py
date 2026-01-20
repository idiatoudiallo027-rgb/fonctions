#ecrire une fonction en python qui calcul la somme d'une liste de nombres
def somme(*nombres):
    """Cette fonction calcule la somme des nombres introduits"""
    return sum(nombres)
print(somme(1,2,3))
help(sum)
