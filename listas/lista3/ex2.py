
salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0] 


def alterar(salarios):
    ultimo = 0

    print(f'Lista original: {salarios}')

    salarios[2] = 2300.0
    print(f'Lista modificada: {salarios}')

    busca = float(input('Digite um valor para buscar: '))
    if busca in salarios:
        print(f'Salário encontrado, removendo...')
        salarios.remove(busca)
        print(f'Lista modificada: {salarios}')

    else:
        print(f'Salário inexistente.')

    ultimo = salarios[-1]
    salarios.pop()
    print(f'Salário removido: {ultimo}')
    print(f'Lista modificada: {salarios}')

alterar(salarios)