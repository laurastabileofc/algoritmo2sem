# return
#   valor total da compra
#   produto mais caro


def mercado(carrinho):
    valor_total = []
    valor_produto = 0
    valor_caro = None
    id_caro = None
    for produto in carrinho:
        valor_produto = produto[1] * produto[2]
        valor_total.append(valor_produto)
        if valor_caro is None or valor_produto > valor_caro:
            valor_caro = valor_produto
            id_caro = produto[0]

    return sum(valor_total), (id_caro,valor_caro)

def main():
    carrinho = [
    (101, 3, 12.50), #37,5
    (102, 2, 35.00), #70
    (103, 5, 8.00), #40
    (104, 1, 55.00) #55
]

    total, produto_caro = mercado(carrinho)
    print(f'Valor total: R${total:.2f}')
    print(f'Id do produto mais caro: {produto_caro[0]}')
    print(f'Valor total do produto mais caro: {produto_caro[1]:.2f}')

main()