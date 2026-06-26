Nk = input().split()
N = int(Nk[0])
K = int(Nk[1])
A = input().split()
for i in range(N):
    A[i] = int(A[i]) 
A.sort()
NotaCorte = abs(N - K)
print(A[NotaCorte])