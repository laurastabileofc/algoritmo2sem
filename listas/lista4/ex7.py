import csv

print('Menu de opções: ')
print('1 - criar arquivo')
print('2 - adicionar produto')
print('3 - ver produto')
print('4 - atualizar produto')
print('5 - excluir produto')

opcao = input('Digite sua opção: ')

match opcao:
    case '1': #criar
        with open('arquivos/produtos.csv', 'w',newline='' ,encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(['codigo', 'descricao', 'preco'])

        print('Arquivo criado')

    case '2': #adicionar produto
        produto_existe = False 
        codigo = input('Digite o código do produto que deseja adicionar: ')

        with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)

            for linha in leitor:
                if linha[0] == codigo:
                    produto_existe = True
                    break
        
        if not produto_existe:
            descricao = input('Descrição: ')
            preco = input('Preço: ')

            with open('arquivos/produtos.csv', 'a', newline='', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerow([codigo, descricao, preco])

                print(f'Produto cadastrado!')
        
        else:
            print('Esse produto ja foi cadastrado. ')

    case '3': #ver
        cod_ver = input('Digite o código do produto que deseja ver: ')

        produto_existe = False

        with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)

            for linha in leitor:
                if linha and linha[0] == cod_ver:
                    produto_existe = True
                    print(f'Código: {linha[0]}, Descrição: {linha[1]}, Preço: R${linha[2]}')
                    break

        if not produto_existe:
            print('Produto inexistente')

    case '4': #atualizar
        cod_atualizar = input('Digite o código do produto que deseja atualizar: ')

        produto_existe = False

        # verificando se existe
        with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)

            for linha in leitor:
                if linha and linha[0] == cod_atualizar:
                    produto_existe = True
                    break


        if produto_existe:
            produtos = []

            nova_descricao = input('Nova descricao: ')
            novo_preco = input('Novo preço: ')

            with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
                leitor = csv.reader(arquivo)

                for linha in leitor:
                    if not linha:
                        continue
                    if linha[0] == 'codigo':
                        produtos.append(linha)
                    elif linha[0] == cod_atualizar:
                        produtos.append([cod_atualizar, 
                        nova_descricao, novo_preco])
                    else: 
                        produtos.append(linha)

            with open('arquivos/produtos.csv','w', newline='', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerows(produtos)

            print(f'Produto atualizado!')

        else:
            print('Produto inexistente')

    case '5': #excluir
        produto_existe = False

        cod_excluir = input('Codigo do produto que deseja excluir: ')

        with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)

            for linha in leitor:
                if linha and linha[0] == cod_excluir:
                    produto_existe = True 
                    break 

        if produto_existe:
            produtos = []
            with open('arquivos/produtos.csv', 'r', encoding='utf-8') as arquivo:
                leitor = csv.reader(arquivo)

                for linha in leitor:
                    if not linha:
                        continue
                    if linha[0] == 'codigo' or linha[0] != cod_excluir:
                        produtos.append(linha)

            with open('arquivos/produtos.csv', 'w', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerows(produtos)
            
            print(f'Produto excluído')

        else:
            print(f'Produto inexistente')

