def premier(n):
    if n<=1:
        print("pas premier")
    else:
        div=0
        for i in range(1,n+1):
            if n%i==0:
                div=div+1
    if div==2:
        print("est premier")
    else:
        print("pas premier")
premier(12)

 #CALCULER DE L'AIRE D'UN CERCLE 