def calcul_total(prix, remise=0, frais=5):
    total = prix - (prix * remise / 100) + frais
 
    return total

print(calcul_total(101))
print(calcul_total(100, 10))
print(calcul_total(200, frais=0))
    