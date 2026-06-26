Nk = input().split()
N = int(Nk[0])
K = int(Nk[1])
NL = input().split()
for i in range(N):
    NL[i] = int(NL[i])
cont = 0
for seta1 in range(N - 1):
    for seta2 in range(seta1 + 1, N):
       if NL[seta2] + NL[seta1] == K:
            cont = cont + 1
print(cont)