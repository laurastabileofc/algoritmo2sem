# 7 - Análise de Turbulência em Voo: Os sensores de um avião registram a altitude a cada
# minuto (lista de números). Uma turbulência severa é caracterizada por uma queda de
# altitude maior que 500 metros em um único minuto.
# Retorno exigido: True ou False se houve turbulência severa, e a maior queda
# registrada em um minuto durante todo o voo

# turbulencia severa
# maior queda

altitudes = [1000, 2000, 1400, 800, 700]

def turbulencia(altitudes):
    turbulencia_severa = False
    maior_queda = 0

    for i in range(1, len(altitudes)):
        if altitudes[i] < altitudes[i-1]:
            queda = altitudes[i-1] - altitudes[i]
            if queda > maior_queda:
                maior_queda = queda

            if queda > 500:
                turbulencia_severa = True

    return maior_queda, turbulencia_severa

resultado = turbulencia(altitudes)
print(f'{resultado}')