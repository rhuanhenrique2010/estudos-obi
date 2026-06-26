N = int(input())
P = int(input())
cont = 0
while P * 2 <= N:
    P = P * 2
    cont = cont + 1
print(cont)
