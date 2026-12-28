article = (input("Article:"))
prix = float(input("prix:"))
quantite = int (input("Quantité:"))
remise = float(input("remise en %:"))
t = quantite * prix
x = t * remise/ 100
pay = t - x
print(f"article : {article}")
print(f"prix {prix :.2F} DH")
print(f" total {t :.2f}DH")
print(f"remise {x:.2f}DH")
print(f" payer {pay:.2f}DH")
