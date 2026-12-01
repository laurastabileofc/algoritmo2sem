trajetos = [100, 150, 200, 180, 120]
limite = 500

def quilometragem(trajetos, limite):
    km_total = sum(trajetos)
    soma = 0
    dia = None

    if km_total > limite:
        recolher = True
        for i in range (len(trajetos)):
            soma += trajetos[i]

            if soma > limite:
                dia = i
                break
    else: 
        recolher = False

    return km_total, dia, recolher

resultado = quilometragem(trajetos, limite)
print(f'{resultado}')