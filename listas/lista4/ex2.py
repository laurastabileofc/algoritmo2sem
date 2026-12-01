import csv

with open('arquivos/clientes.csv', 'a', newline='', encoding='utf-8') as arquivo:
    escritor = csv.writer(arquivo)

    cod_cli = input('Digite seu código: ')
    nome = input('Digite seu nome: ')
    endereco = input('Digite seu endereço: ')
    fone = input('Digite seu telefone: ')

    escritor.writerow([cod_cli, nome, endereco, fone])

print('Cliente cadastrado!')
