matriz = [[1, 2], [3, 4], [5, 6]]

print(f'Matriz original:')
for linha in matriz:
    print(*linha)

matriz[1][0] = 99

print(f'Matriz modificada:')
for linha in matriz:
    print(*linha)

transposta = []


def transpor(matriz):

    for i in range(2):
        linha = []
        
        for j in range(3):
            linha.append(matriz[j][i])

        transposta.append(linha)

    print(f'Matriz transposta:')
    for linha in transposta:
        print(*linha)

transpor(matriz)