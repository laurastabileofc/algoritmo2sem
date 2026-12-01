lista1 = [1, 1, 1]
lista2 = [2, 2, 2, 3, 3]

def concatenacao_alternada(lista1, lista2):
    lista_intercalada = []
    for i in range(max(len(lista1),len(lista2))): #o max analisa e escolhe o maior entre as duas opções
        if i < len(lista1): #o i analisa se ainda existe na lista
            lista_intercalada.append(lista1[i])
        if i < len(lista2):
            lista_intercalada.append(lista2[i])
    return lista_intercalada

resultado = concatenacao_alternada(lista1, lista2)
print(f'{resultado}')
