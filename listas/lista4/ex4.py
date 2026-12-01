import csv


cod_cli = input('Informe o codigo do cliente que deseja excluir:')

cliente_existe = False

with open('arquivos/clientes.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)

    for cliente in leitor:
        if cliente and cliente[0] ==cod_cli:
            cliente_existe = True 
            break

if cliente_existe:
    clientes = []

    with open('arquivos/clientes.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)

        for cliente in leitor:
            if cliente and cliente[0] != cod_cli:
                clientes.append(cliente)

    with open('arquivos/clientes.csv', 'w', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(clientes)


    recebimentos = []

    with open('arquivos/recebimentos.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.reader(arquivo)

        for recibimento in leitor:
            if not recebimento:
                continue
            if recebimento[0] == 'Num_doc':
                recebimentos.append(recebimento)
            elif recebimentos and  recebimento[4] != cod_cli:
                recebimentos.append(recebimento)

    with open('arquivos/recebimentos.csv', 'w', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(recebimentos)

    print('Cliente e seus recebimentos excluidos')

else:
    print('Cliente não existe')