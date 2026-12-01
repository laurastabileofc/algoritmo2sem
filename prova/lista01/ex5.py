pesos = [5,15,30,100,43,24]
peso_min = 20
peso_max = 50
# aprovados = 30,43,24

def colheita(pesos,peso_min,peso_max):
    aprovados = []
    reprovados = []
    for peso in pesos:
        if peso > peso_min and peso < peso_max:
            aprovados.append(peso)
        else:
            reprovados.append(peso)
    perda = len(reprovados) / len(pesos) * 100

    return aprovados, reprovados, perda

resultado = colheita(pesos,peso_min,peso_max)
print(f'{resultado}')