import numpy as np 

# num = int(input('Digite um valor para fatoriar: '))

# resultado = 1
# def fatoriar(num, resultado):

#     for i in range(1, num+1):
#         resultado *= i

#     print(f'{num}!: {resultado}')

# fatoriar(num, resultado)


# def fatorial(n):
#     if n == 0 or n == 1:
#         return 1

#     return n * fatorial(n-1)

# resultado = fatorial(4)
# print(f'4!: {resultado}')

# def inverter_str(txt):
#     if len(txt)<=1:
#         return txt

#     return txt[-1] + inverter_str(txt[:-1])

# print(inverter_str('OI'))


def eh_palindromo(txt):
    if len(txt)<=1:
        return True
    if txt[0] != txt[-1]:
        return False
    return eh_palindromo(txt[1:-1])

print(eh_palindromo('arara'))
print(eh_palindromo('python'))