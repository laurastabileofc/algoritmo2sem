# 6 - Sistema de Alerta de Manutenção de Frota: Um ônibus transmite diariamente a
# quilometragem percorrida. Você receberá uma lista com esses trajetos diários e o limite
# de quilometragem para a revisão do motor
# Retorno exigido: A quilometragem total acumulada, o dia (índice da lista) em
# que o limite foi ultrapassado, e um booleano (True ou False) indicando se o
# ônibus precisa ser recolhido imediatamente.

# km total ok
# dia que ultrapassou ok
# booleano ok

trajetos = [300, 100, 70, 50, 500]
limite = 1000

def manutencao(trajetos, limite):
    total = sum(trajetos)
    soma = 0
    dia_ultrapassou = None

    if total > limite:
        recolher = True
        for i in range(len(trajetos)):
            soma += trajetos[i]

            if soma > limite:
                dia_ultrapassou = i
                break
    else:
        recolher = False 

    return total, recolher, dia_ultrapassou

resultado = manutencao(trajetos, limite)
print(f'{resultado}')