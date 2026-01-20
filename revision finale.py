message="Python est super!"
print(len(message))   #longueur de la chaine
print(message[0:2])        #afficher les deux premiers caracteres
print(message.count("e"))    #compter le nombre d'occurence de "e"
for i in range(len(message)):
    if i%2==0:
        print(message[i],end=" ")
print("")    #afficher les caracteres d'indice pair

message=message.replace(" ",",")      #remplacer les espaces par des virgules
print(message)
print(message[-1])



