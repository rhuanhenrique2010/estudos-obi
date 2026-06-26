N = int(input())
a = input().split()
for i in range(N):
    a[i] = int(a[i])
maior = 0
cont = 0
for i in range(N-1, -1, -1):
    if a[i] > maior:
        cont += 1
        maior = a[i]
visiveis = abs(N - cont)
print(visiveis)