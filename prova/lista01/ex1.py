lista = [5, 10, 15, 20, 25, 30]
k = int(input('Digite o tamanho da janela: '))

def media_movel(lista, k):
    medias = []
    for i in range(len(lista) - k + 1):
        janela = lista[i:i+k] #definimos o tamanhoda janela, inicio:fim
        media = sum(janela) / len(janela)
        medias.append(media)
    return medias

resultado = media_movel(lista, k)
print(f'{resultado}')