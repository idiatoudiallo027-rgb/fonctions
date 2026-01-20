liste=[3,5,7,2,8,6,9]
#indice_to_remove=[]
liste.reverse()
print(liste)
print(liste[0:2])
impair =[]
for i in range (len(liste)):
    if liste[i]%2 !=0:
        impair.append(liste[i])
print(impair)
carre =[]
for n in impair:
    carre.append(n*n)
print(impair + carre)








