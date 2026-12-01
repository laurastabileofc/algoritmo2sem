def verificar(obstaculos, jogador):
    contador = 0
    colisao = False

    for obstaculo in obstaculos:
        distancia_x = abs(jogador[0]-obstaculo[0]) 
        distancia_y = abs(jogador[1]-obstaculo[1])
        soma_raios = jogador[2] + obstaculo[2] 

        if distancia_x + distancia_y < soma_raios:
            colisao = True
            contador += 1
        
    return colisao, contador
    
def main():
    jogador = (5, 5, 2)

    obstaculos = [
        (6, 6, 2),
        (10, 10, 1),
        (4, 5, 1),
        (15, 15, 3),
        (5, 8, 2)
    ]

    booleano, contagem = verificar(obstaculos, jogador)

    if booleano:
        print(f'Impacto detectado! Total de colisões: {contagem}')
    else:
        print(f'Caminho livre')
    

main()

