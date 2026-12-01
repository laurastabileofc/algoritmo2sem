import numpy as np 

# media de cada aluno
# qual avaliação obteve maior media
# notas < 6 = 6
# remover a ultima coluna

notas = np.array([
    [5.0, 7.5, 6.0], 
    [8.0, 9.0, 4.0], 
    [3.5, 5.0, 6.5], 
    [7.0, 6.0, 8.5]
])

def calcular_notas(notas):
    print(f'Matriz original:')
    for linha in notas:
        print(*linha)

    media_alunos = np.mean(notas, axis=1)
    print(f'Média de alunos: {media_alunos}')

    media_avaliacao = np.mean(notas, axis=0)
    print(f'Média das avaliações: {media_avaliacao}')

    indice_maior = np.argmax(media_avaliacao)
    print(f'Avaliação com maior média: {indice_maior +1 }')

    notas[notas<6] = 6
    print(f'Notas atualizadas:')
    for linha in notas:
        print(*linha)

    nova_matriz = np.delete(notas, -1, axis=1)
    print(f'Última coluna removida:')
    for linha in nova_matriz:
        print(*linha)


calcular_notas(notas)

