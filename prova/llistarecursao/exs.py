# EX 1 - contagem crescente

# n = 5
# def contagem(n):
#     if n == 1:
#         print(n)
#         return

#     contagem(n-1)
#     print(f'{n}')

# contagem(n)


# EX 2 - soma de naturais

# n = 5
# def soma(n):
#     if n == 1:
        
#         return 1

#     return n + soma(n-1)

# resultado = soma(n)
# print(f'{resultado}')


# EX 3 - tamanho da lista

# lista = [1, 2, 3]
# def contar(lista):
#     if lista == []:
#         return 0

#     return 1 + contar(lista[1:])

# resultado = contar(lista)
# print(f'{resultado}')

# EX 4 - maior numero da lista

# lista = [3, 8, 2, 15, 6]
# def maior(lista):
#     if len(lista) == 1:
#         return lista[0]

#     maior_todos = maior(lista[1:])

#     if lista[0]>maior_todos:
#         return lista[0]

#     else: 
#         return maior_todos


# resultado = maior(lista)
# print(resultado)


# EX 5 - contagem de ocorrências

lista = [2, 5, 2, 8, 2]

def ocorrencias(lista, numero):
    if len(lista) == 1:
        if lista[0] == numero:
            return 1
        else: 
            return 0

    resultado_encontrado = ocorrencias(lista[1:], numero)

    if lista[0] == numero:
        return 1 + resultado_encontrado
    else:
        return resultado_encontrado

resultado = ocorrencias(lista, 2)
print(resultado)