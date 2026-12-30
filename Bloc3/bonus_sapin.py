

n = int(input("hauteur : "))

for i in range(1, n + 1):
    double = "*" * (2 * i - 1)
    e = n - i
    print(" " * e + double)