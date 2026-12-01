# 5 - Controle de Qualidade Agrícola: Uma fazenda colhe maçãs e as classifica pelo peso
# (em gramas). Você receberá a lista de pesos, o peso mínimo para exportação e o peso máximo.
# Retorno exigido: Uma lista contendo os pesos aprovados, uma segunda lista com
# os pesos descartados, e a porcentagem de perda da safra (número float)

# pesos aprovados
# pesos descartados
# porcentagem

peso_min = 5
peso_max = 50
pesos = [5, 20, 70, 15, 3, 10]

def exportacao(pesos, peso_min, peso_max):
    lista_aprovados = []
    lista_reprovados = []

    for i in pesos:
        if peso_min <= i <= peso_max:
            lista_aprovados.append(i)
        else:
            lista_reprovados.append(i)

    porcentagem = len(lista_reprovados) * 100 / len(pesos)
    
    return lista_aprovados, lista_reprovados, porcentagem

resultado = exportacao(pesos, peso_min, peso_max)
print(f'{resultado}')

