# return:
#   maior e menor valor
#   média dos elementos 
#   quantidade de numeros pares

n = int(input('Quantos números deseja cadastrar? '))

def calcular(n):
    lista = []
    pares = 0

    for i in range(n):
        numero = int(input('Digite um valor: '))
        lista.append(numero)

        if numero % 2 == 0:
            pares += 1

    
    print(f'Maior: {max(lista)}')
    print(f'Menor: {min(lista)}')

    media = sum(lista) / len(lista)
    
    print(f'Média: {media:.2f}')
    print(f'Quantidade de pares: {pares}')

calcular(n)
