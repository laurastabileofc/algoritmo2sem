# (a) Gere uma sublista contendo apenas os elementos localizados
# nos índices pares; 
# (b) Gere uma sublista contendo apenas os números ímpares (por
# valor); 
# (c) Crie uma cópia da lista inteira invertida sem utilizar o método `.reverse()`.


numeros = [10, 7, 22, 15, 8, 3, 40, 11]

def fatiar(numeros):
    impares = [] 

    indices_pares = numeros[::2]
    print(f'Números nos índices pares: {indices_pares}')

    for numero in numeros:
        if numero % 2 != 0:
            impares.append(numero)
    print(f'Números ímpares: {impares}')

    invertida = numeros[::-1]
    print(f'Lista invertida: {invertida}')

fatiar(numeros)
