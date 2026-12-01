# return:
#   dia com menos funcionarios
#   lista dos medicos q farao plantao

medicos = [
    [1, 2, 3, 5], #medico 0 
    [1, 3, 4, 5], #1
    [2, 3, 5], #2
    [1, 2, 3, 4] #3
]

# return (4, [1, 3])

def plantao(medicos):
    dia_critico = None
    menor_qtd = None
    medicos_criticos = []

    for dia in range(1,6):
        # os dias serão 1, 2, 3, 4, 5
        dispo = []
        
        # aqui acessamos o indice de cada medico, sendo: medico[0], medico[1]...
        for i in range(len(medicos)):
            # aqui verificamos se o dia(1, 2, 3, 4, 5) está na sublista de cada medico, se sim, colocamos como disponivel
            if dia in medicos[i]:
                dispo.append(i)
        


