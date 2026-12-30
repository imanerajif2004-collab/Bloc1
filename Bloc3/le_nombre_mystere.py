secret = 37
essai = 0
nombre=0
while nombre !=secret:
    nombre= int (input("Ton nombre:"))
    essai+=1
    if nombre < secret:
        print("Trop petit")
    else :
        print("Trop grand")
print ("Bravo, trouvé en ", essai,"essais")