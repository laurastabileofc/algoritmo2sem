escala = [
    [1, 2, 3, 4],  
    [2, 3, 5],  
    [1, 4, 6],  
    [4, 6]  
]



def escalar(escala):

    dias_unicos = []
    for dias_medico in escala:
        for dia in dias_medico:
            if dia not in dias_unicos:
                dias_unicos.append(dia)

    medico_dia = []
    for dia in dias_unicos:
        qtd_medicos = 0
        for dia1 in escala:
            if dia in dia1:
                qtd_medicos += 1

        medico_dia.append([dia,qtd_medicos])

    menor_dia = 0
    menor_qtd_medicos = 999
    for item in medico_dia:
        if menor_qtd_medicos > item[1]:
            menor_qtd_medicos = item[1]
            menor_dia = item[0]

    ids_medicos = []
    for medico in escala:
        for dia in medico:
            if dia == menor_dia:
                ids_medicos.append(escala.index(medico))
    

    return menor_dia, ids_medicos
        

resultado = escalar(escala)
print(f'{resultado}')