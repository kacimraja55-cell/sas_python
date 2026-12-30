prix_cmt=float(input("entrer prix:"))
heure=int(input(" entrer heure:")) 

if heure < 0 or heure > 23 or prix_cmt < 0:
    print("erreur")
if heure < 6 or heure >= 20:
    payez=prix_cmt*1.5
    print(f"prix a payez:{payez:.2f}DH")
else:
    payez=prix_cmt
    print(f"prix a payez:{payez:.2f}DH")
   