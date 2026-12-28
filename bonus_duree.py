duree = int(input("Duree en secondes : "))
heures = duree // 3600
reste = duree % 3600
minute = reste //60
s= reste%60
print(f"heures {heures} , minute {minute} , seconde {s}")
