prix = float(input("prix au compteur:"))
heure = int (input("Heure (0 à 23):"))
if prix < 0 or heure <0 or heure > 23:
    print ("erreur : heure existe pas")
elif heure <=6 or heure >= 20 :
     prix = prix * 1.5
     print (f"prix :{ prix:.2f} dh")
else:
     print (f"prix :{prix:.2f} dh")


