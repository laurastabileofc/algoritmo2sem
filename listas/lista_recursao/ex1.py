# Escreva uma função recursiva que receba uma lista de números inteiros e retorne a soma de todos os seus elementos sem utilizar o comando 'sum()' nem laços 'for/while'.

lista = [1, 2, 3]
def somar_lista(lista):
    if len(lista) == 1:
        return lista[0]
    return lista[0] + somar_lista(lista[1:])

resultado = somar_lista(lista)
print(f'{resultado}')


lista = [2, 2, 2]

def somar(lista):
    if len(lista) == 0:
        return 0
    
    return lista[0] + somar(lista[1:])

resultado = somar(lista)
print(f'{resultado}')











