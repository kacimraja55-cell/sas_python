article=input("article:")
prix=float(input("prix:"))
Quantité=int(input("Quantité:"))
remise=float(input("remise:"))
print(f" {Quantité} x  {article}")
total=Quantité * prix
remise_final=total  * remise /100
payer = total - remise_final
print(f"total: {total:.2f} DH")
print(f"remise_final: {remise_final:.2f} DH")
print(f"payer: {payer:.2f} DH")
