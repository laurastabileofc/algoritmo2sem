# Implemente uma função recursiva 'potencia(base, expoente)' para calcular a^b para expoentes inteiros >= 0 sem utilizar o operador de potência '**'.

base = 2
expoente = 2

def potencia(base, expoente):
    # segurança
    if not isinstance(expoente, int) or expoente < 0:
        raise ValueError ('o expoente deve ser inteiro >= 0')

    # caso base
    if expoente == 0:
        return 1

    # recursividade
    return base * potencia(expoente-1)

resultado = potencia(base, expoente)
print(f'{resultado}')


