"""def double_affiche(x):
    print(x * 2)

a = double_affiche(4)
print("a =", a)"""

"""def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2

print("tout va bien")"""

def mention(note):
    if note <10:
        return("échec")
    if note <12:
        return("passable")
    if note <14:
        return("assez bien")
    if note < 16:
        return("bien")
    if note < 18:
        return("trés bien")

print (mention (8))
print (mention (11))
print (mention (13))
print (mention (15))
print (mention(17))