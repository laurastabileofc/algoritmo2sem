sinais = [1,0,0,0,1,0,1,0,0,1,1,0,1,0,0]

def decodificador(sinais):
    indices = []

    for i in range(len(sinais)):
        if sinais[i] == 1:
            if sinais[i+1] == 0 and sinais[i+2] == 0:
                indices.append(i)

    return len(indices), indices

resultado = decodificador(sinais)
print(f'{resultado}')