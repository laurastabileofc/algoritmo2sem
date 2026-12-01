import csv

# with open ('clientes.csv', 'w', encoding='utf-8') as arquivo:
#     escritor = csv.writer(arquivo)
#     escritor.writerow('Cod_cli, Nome, Endereço, Fone\n')

# with open ('recebimentos.csv', 'w', encoding='utf-8') as arquivo:
#     escritor = csv.writer(arquivo)
#     escritor.writerow('Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cl\n')

def criar_arquivo(nome_arquivo, campos):
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(campos)


criar_arquivo('arquivos/clientes.csv', ['Cod_cli', 
'Nome', 
'Endereço', 
'Fone'])

criar_arquivo('arquivos/recebimentos.csv', [
    'Num_doc', 
    'Valor_doc',
    'Data_Emissao',
    'Data_Vencimento',
    'Cod_cli'
])