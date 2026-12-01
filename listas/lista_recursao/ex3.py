# Crie uma função recursiva que receba um número inteiro N e imprima a contagem regressiva de N até 1.

n = 10
def regressiva(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError('n deve ser inteiro e maior que 0')

    if n ==0:
        print('Lançar!')
        return

    print(n)

    regressiva(n-1)

regressiva(n)


n = 5
def regressao(n):
    if n == 0:
        print(f'lançar!')
        return

    print(f'{n}')
    regressao(n-1)

regressao(n)