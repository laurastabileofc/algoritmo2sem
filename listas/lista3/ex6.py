matriz = []

def criar_matriz(matriz):
    principal = []
    secundaria = []

    for i in range(3):
        linha = []

        for j in range(3):
            n = int(input(f'Digite um valor [{i}] [{j}]: '))
            linha.append(n)

        matriz.append(linha)

    print(f'Matriz: ')
    for linha in matriz:
        print(*linha)

    for i in range(3):
        principal.append(matriz[i][i])
        secundaria.append(matriz[i][2-i])

    print(f'Diagonal principal: {principal}')
    print(f'Diagonal secundaria: {secundaria}')


criar_matriz(matriz)           