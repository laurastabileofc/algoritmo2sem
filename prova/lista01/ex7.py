altitudes = [3000, 2200, 2200, 2100, 1500, 1700]

def turbulencia(altitudes):
    turbulencia = False
    maior_queda = 0
    for i in range(len(altitudes) - 1):
        queda = altitudes[i] - altitudes[i+1]
        if queda > 500:
            turbulencia = True
        if queda > maior_queda:
            maior_queda = queda


    return turbulencia, maior_queda

resultado = turbulencia(altitudes)
print(f'{resultado}')