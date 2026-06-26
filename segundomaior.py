numeros = input().split()
for i in range(len(numeros)):
    numeros[i] = int(numeros[i])
maior = numeros[0]
for  i in range(len(numeros)):
    if numeros[i] > maior:
        maior = numeros[i]
numeros.remove(maior)
segundo = numeros[0]
for  i in range(len(numeros)):
    if numeros[i] > segundo:
        segundo = numeros[i]
print(segundo)