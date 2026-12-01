# temp max: 35°
# umidade min: 20%

# return:
#   id sensor que disparou alerta
#   tupla com (maior_temp e menor_umidade)


def verificar(sensores):
    ids_alerta = []
    maior_temp = sensores[0][1]
    menor_umidade = sensores [0][2]

    for sensor in sensores:
        if sensor[1] > maior_temp:
            maior_temp = sensor[1]
        if sensor[2] < menor_umidade:
            menor_umidade = sensor[2]
        if sensor[1] > 35 or sensor[2] < 20:
            ids_alerta.append(sensor[0])

    return ids_alerta, (maior_temp, menor_umidade)

def main():
    sensores = [
    (0, 29, 10), #alert (0)
    (1, 38, 25), #alert (1)
    (2, 33, 30),
    (3, 45, 15), #alerta (3)
    (4, 27, 50)
]

    resultado = verificar(sensores)
    print(f'{resultado}')
    
    
main()