votos = [2, 1, 3, 2, 0, 1, 2, 3, 0, 2]
v_branco = 0

# return:
# lista de listas
# id vencedor
# porcentagem em branco

def urna(votos, v_branco):
    candidatos = []
    resultado = []
    mais_votos = 0
    vencedor = None

    for voto in votos: #se o numero que aparecer na lista ('voto') nao estiver em 'candidatos' ele adicionará no fim
        if voto not in candidatos:
            candidatos.append(voto)

    for candidato in candidatos:
        qtd = 0
        # vai percorrer a lista de candidatos e percorrer a lista de votos, se ambos forem iguais a contagem aumentará
        for voto in votos:
            if voto == candidato:
                qtd += 1
        
        resultado.append([candidato,qtd])

    for candidato in resultado:
        if candidato[0] != 0:
        #indice [0] indica a posição do id
        # com o 'for' cada linha representa um candidato, ex: ([2,4], [3,1])
            if candidato[1] > mais_votos:
            # indice [1] representa qtd
                mais_votos = candidato[1]
                vencedor = candidato[0]
        if candidato[0] == 0:
            v_branco = candidato[1]
            pct_b = v_branco / len(votos) * 100

    return resultado, vencedor, pct_b

result = urna(votos, v_branco)
print(f'{result}')
