# return: 
#  pixels escuros
#  lista das medias


def imagem(pixels):
    novos_pixels = []
    contador = 0

    for pixel in pixels:
        media = (pixel[0] + pixel[1] + pixel[2]) // 3 
        novos_pixels.append(media)
        if pixel == (0, 0, 0):
            contador += 1

    return novos_pixels, contador

def main():
    pixels = [
        (255, 0, 0),
        (0, 0, 0),
        (100, 150, 200),
        (255, 255, 255),
        (0, 0, 0),
        (30, 60, 90)
    ]

    nova_lista, pixels_escuros = imagem(pixels)
    print(f'Nova imagem: {nova_lista}')
    print(f'Quantidade de pixels escuros: {pixels_escuros}')

main()
