import csv 

num_doc = input('Numero do documento: ')
valor_doc = input('Valor: ')
data_emissao = input('Data de emissao: ')
data_vencimento = input('Data de vencimento:')
cod_cli = input('Codigo do cliente: ')

cliente_existe = False

with open('arquivos/clientes.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)

    for cliente in leitor:
        if not cliente:
            continue
        if cliente[0] == 'Cod_cli': #compara o cabeçalho
            continue
        if cliente[0] == cod_cli: #compara o codigo
            cliente_existe = True
            break

if cliente_existe:
    with open('arquivos/recebimentos.csv', 'a', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo)

        escritor.writerow([num_doc, valor_doc, data_emissao, data_vencimento, cod_cli])

        print('Recebimento cadastrado')

else:
    print('Cliente não encontrado')