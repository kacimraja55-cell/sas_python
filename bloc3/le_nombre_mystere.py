n=0
essais=0
while n != 37:
    n=int(input("ton nombre :"))
    essais=essais+1
    if n > 37:
        print("trop grand")
    elif n < 37:
        print("trop petit")
    else:                        
        print(f"bravo , trouver en essais  {essais}")


  