import numpy as np

notas = np.array([5.5, 8.0, 4.5, 9.0, 6.5])

def processar(notas):

    print(f'Notas originais: {notas}')

    notas = np.insert(notas, 2, 7)
    print(f'Nota 7 adicionada: {notas}')

    notas[notas<6] = 6
    print(f'Notas substituidas por 6: {notas}')

    notas = np.delete(notas, 4)
    print(f'Nota removida: {notas}')



processar(notas)