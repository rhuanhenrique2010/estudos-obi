A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = False
D1 = D
while E != True:
    if abs(D1 - C) >= A and (D1 - C) <= B:
        E = True
    else:
        D1 = D1 + D
    if abs(D - C) > B:
        print("N")
        break
if abs(D1 - C) > A and (D1 - C) < B:
    print("S")