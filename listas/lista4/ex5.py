import csv

cod_cli = input('Informe o codigo do cliente que deseja alterar:')

cliente_existe = False

with open('arquivos/clientes.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)

    for cliente in leitor:
        if cliente and cliente[0] == cod_cli:
            cliente_existe = True 
            break

if cliente_existe:
    clientes = []

    novo_nome = input('Novo nome: ')
    novo_endereco = input('Novo endereço: ')
    novo_fone = input('Novo fone: ')

    with open('arquivos/clientes.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)
        
        for cliente in leitor:
            if not cliente:
                continue
            if cliente and cliente[0] == cod_cli:
                clientes.append([cod_cli, novo_nome, novo_endereco, novo_fone])
            else:
                clientes.append(cliente)

    with open('arquivos/clientes.csv', 'w', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(clientes)


else:
    print('Cliente não existe')