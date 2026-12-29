a = float(input("a:"))
b = float(input("b:"))
c = float(input("c:"))
if a == 0 or b==0 or c==0 :
 print ("null")
else :
   negatif = 0
   if a<0 :
     negatif += 1
   if b<0 :
     negatif += 1
   if c<0 :
     negatif +=1
   if negatif % 2 == 0:
     print ("positif")
   else:
     print ("negatif")
     
 

