N = int(input())
R = int(input())
P = int(input())
soma = N
cont = 0
infectados = N
while soma < P:
    infectados = soma * R 
    soma = soma + infectados
    cont = cont + 1
print(cont)