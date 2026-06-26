N_M = input().split()
N = int(N_M[0])
M = int(N_M[1])
soma = 0
for i in range(N):
    PGC = input().split()
    P = int(PGC[0])
    G = int(PGC[1])
    C = int(PGC[2])
    P1 = P * 4
    G2 = G * 9
    C3 = C * 4
    PGCtotal = P1 + G2 + C3
    soma = soma + PGCtotal
sobra = abs(soma - M)
print(sobra)