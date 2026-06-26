pc = input().split()
P1 = int(pc[0])
C1 = int(pc[1])
P2 = int(pc[2])
C2 = int(pc[3])
if P1 * C1 == P2 * C2:
    print("0")
if P1 * C1 > P2 * C2:
    print("-1")
if P1 * C1 < P2 * C2:
    print("1")