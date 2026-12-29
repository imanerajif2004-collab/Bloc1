volume = float (input("e volume en m³:"))
if volume < 0 :
    print ("erreur: le volume est négatif")
elif volume <= 6 :
    prix = volume *2
elif volume <= 20 :
  prix = (6 * 2) + (volume - 6) * 5
elif volume > 20 :
        prix = (6 * 2) + (14 * 5) + (volume - 20) * 8

print (f"payer : {prix : .2f}dh")