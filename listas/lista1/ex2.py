lista = [10, 20, 30, 40, 50]
n = int(input('Digite um valor para o deslocamento: '))


def deslocamento(lista, n):
    elementos_sobra = lista[-n:]
    elementos = lista[:-n]
    nova_lista = elementos_sobra + elementos

    return nova_lista


resultado = deslocamento(lista, n)
print(f'{resultado}')
