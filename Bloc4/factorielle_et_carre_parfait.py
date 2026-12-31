def factorielle(n):
    r = 1
    for i in range (1, n+1):
        r*= i
    return r
print( factorielle (5))
print(factorielle(0))
def est_carre_parfait(n):
    i = 0
    while i*i < n:
        i+=1
    return i*i == n
print (est_carre_parfait(49))
print (est_carre_parfait(50))


       
        

