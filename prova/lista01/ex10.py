# return:
#   n total de validos
#   indices onde cada valido se inicia

bits = [1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0]
indices = []

def decodificar(bits):
    validos = 0
    for i in range(len(bits)):
        if bits[i] == 1:
            if bits[i+1]==0 and bits[i+2]==0:
                validos += 1
                indices.append(i)

    return validos, indices
            


resultado = decodificar(bits)
print(f'{resultado}')