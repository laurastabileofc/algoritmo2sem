lista1 = [1,1,1,1]
lista2 = [2,2,2,2,3,3,3]
def concatenacao(lista1,lista2):
    lista_nova = []
    if lista1 < lista2:
        for i in range(len(lista1)):
            lista_nova.append(lista1[i])
            lista_nova.append(lista2[i])
            lista2.pop(i)
        for i in range(len(lista2)):
            lista_nova.append(lista2[i])
    return lista_nova
    
resultado = concatenacao(lista1,lista2)
print(f'{resultado}')