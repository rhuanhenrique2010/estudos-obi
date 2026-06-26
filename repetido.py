n = 5
lista = [0, 3, 4, 2, 2]
setaverde = 0
setapreta = setaverde + 1
while setaverde < n - 1:
    setapreta = setaverde + 1
    while setapreta < n:
        if lista[setaverde] == lista[setapreta]:
            print(f"o numero repetido é: {lista[setapreta]}")
        setapreta = setapreta + 1
    setaverde = setaverde + 1
