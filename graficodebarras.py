N = int(input())

respostas = input().split()

for i in range(N):
    respostas[i] = int(respostas[i])
    
maior = respostas[0]
for i in range(N):
    if respostas[i] > maior:
        maior = respostas[i]
        
qtdLinhas = maior
qtdColunas = N

matriz = []

for i in range(qtdLinhas):
    lista = []
    
    for j in range(qtdColunas):
        lista.append(0)
        
    matriz.append(lista)

print(matriz)
for i in range(qtdColunas):
    for j in range(qtdLinhas):

    