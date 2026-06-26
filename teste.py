P = int(input())
D = int(input())
B = int(input())
pontostotal = (D * 2 )+ (B * 3) + P 
if pontostotal >= 150:
    print("B")
elif pontostotal < 150 and pontostotal >= 120:
    print("D")
elif pontostotal < 120 and pontostotal >= 100:
    print("P")
else:
    print("N")