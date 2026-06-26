N = int(input())
P = int(input())
nlista = []
plista = []
cont = 0
for i in range(0, N):
    n = int(input())
    nlista.append(n)
for i in range(0, P):
    p = int(input())
    plista.append(p)
for i in range(plista):
    if nlista[plista[i]] != 0:
        cont = cont + 1
print(Cont)
