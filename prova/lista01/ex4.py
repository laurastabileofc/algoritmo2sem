lista1 = [1, 4, 7]
lista2 = [2, 3, 8, 10]

def merge(lista1, lista2):
    lista_nova = []
    i = 0 #lista1, definindo onde os indices iniciam
    j = 0 #lista2
    while i < len(lista1) and j < len(lista2): #irá durar até a menor lista acabar
        if lista1[i] < lista2[j]: #lista1 = [1, 4, 7], i = 3 pq sao 3 voltas (3 elementos)
            lista_nova.append(lista1[i])
            i += 1
        else:
            lista_nova.append(lista2[j])
            j += 1
    lista_nova += lista1[i:]
    lista_nova += lista2[j:]

    return lista_nova

resultado = merge(lista1, lista2)
print(f'{resultado}')