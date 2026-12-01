import numpy as np 

matriz = np.random.randint(10,99, size = (4,4))

def processar(matriz):

    print(f'Matriz original: ')
    for linha in matriz:
        print(*linha)

    soma_linhas = np.sum(matriz, axis = 1)
    print(f'{soma_linhas}')

    media = np.mean(matriz, axis = 0)
    print(f'{media}')

    nova_matriz = matriz.reshape(2, 8)
    print('Nova matriz: ')
    for linha in nova_matriz:
        print(*linha)
processar(matriz)



