def debug(*args):
    pass
    #print(*args)
MN = input().split()
M = int(MN[0])
N = int(MN[1])
debug(f"tipo = {M} tamanho = {N}")

estoque = []
for i in range(M):
    mn = input().split()
    debug(f"antes = {mn}")
    for j in range(N):
        mn[j] = int(mn[j])
    estoque.append(mn)
    debug(estoque)

cont = 0    
I = int(input())
for i in range(I):
    IJ = input().split()
    debug(IJ)
    tipo = int(IJ[0])
    tamanho = int(IJ[1])
    debug(tipo)
    debug(tamanho)
    debug(IJ)
    debug(f"estoque = {estoque[tipo - 1][tamanho - 1]}")
    if estoque[tipo - 1][tamanho - 1] != 0:
        estoque[tipo - 1][tamanho - 1] -= 1
        cont += 1
    debug(cont)
print(cont)
