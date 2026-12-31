
def factorielle(n):
    r=1
    for i in range(1,n+1):
        r=r*i
    return r
print(factorielle(2))
print(factorielle(0))

def est_carre_parfait(nombre):
    for i in range(1,nombre+1):
        if i*i==nombre:
            return True
    else:
        return False
print(est_carre_parfait(49))


    


    

    


