Nk = input().split()
N = int(Nk[0])
K = int(Nk[1])
NL = input().split()
for i in range(N):
    NL[i] = int(NL[i])
cont = 0
seta1 = 0
seta2 = seta1 + 1
while seta1 < N - 1:
    seta1 = seta2 + 1
    while seta2 < N:
        if NL[seta1] + NL[seta2] == K:
            cont = cont + 1
        seta2 = seta2 + 1
    seta1 = seta1 + 1 
print(cont)