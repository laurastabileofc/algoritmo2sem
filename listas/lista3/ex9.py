produtos = ['Mouse', 'Teclado', 'Monitor']
quantidades = [10, 5, 3]

def controlar_estoque(produtos, quantidades):
    while True:
        print(f'SISTEMA DE CONTROLE DE ESTOQUE.')
        print(f'1 - Cadastrar produto')
        print(f'2 - Listar estoque')
        print(f'3 - Atualizar quantidade')
        print(f'4 - Excluir produto')
        print(f'5 - Sair')

        opcao = int(input('ESCOLHA SUA OPÇÃO: '))

        match opcao:
            case 1:
                cadastro_produto = str(input('Digite um produto: '))
                produtos.append(cadastro_produto)
                cadastro_quantidade = int(input('Digite sua quantidade: '))
                quantidades.append(cadastro_quantidade)

                print(f'Produtos atualizados: {produtos}')
                print(f'Quantidades atualizadas: {quantidades}')

            case 2:
                for i in range(len(produtos)):
                    print(f'{produtos[i]} - {quantidades[i]} unidades')

            case 3:
                produto_atualizar = str(input('Digite o produto para atualizar a quantidade: '))
                if produto_atualizar in produtos:
                    indice = produtos.index(produto_atualizar)
                    quantidade_nova = int(input('Digite a nova quantidade: '))
                    quantidades[indice] = quantidade_nova
                    print(f'{quantidades}')
                else:
                    print(f'Produto inexistente.')

            case 4:
                produto_excluir = str(input('Digite o produto que deseja excluir: '))
                if produto_excluir in produtos:
                    indice = produtos.index(produto_excluir)
                    produtos.pop(indice)
                    quantidades.pop(indice)
                    print(f'Produto excluído. \n{produtos}')

                else:
                    print(f'Produto inexistente.')

            case 5:
                print(f'Sair')
                break


controlar_estoque(produtos, quantidades)