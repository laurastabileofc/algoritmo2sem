import numpy as np

def processar():
    vetor = np.arange(10, 51, 5)
    print(f'Lista original: {vetor}')

    vetor_quadrado = vetor ** 2
    print(f'Vetor ao quadrado: {vetor_quadrado}')

    filtrados = vetor_quadrado[vetor_quadrado > 500]
    print(f'Maiores que 500: {filtrados}')


processar()
