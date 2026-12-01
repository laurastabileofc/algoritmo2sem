import csv

print('Menu de opções: ')
print('1 - Criar')
print('2 - Incluir')
print('3 - Sair')

opcao = input('Digite a sua opção: ')

match opcao:
    case '1':
        with open('arquivos/cadastro_notas.csv', 'w', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(['numero', 'nome', 'nota1', 'nota2'])

        print(f'Arquivo criado!')

    case '2':
        with open('arquivos/cadastro_notas.csv', 'a', newline='', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)

            numero = input('Numero: ')
            nome = input('Nome: ')
            nota1 = input('Nota 1: ')
            nota2 = input('Nota 2: ')

            escritor.writerow([numero, nome, nota1, nota2])

        with open('arquivos/cadastro_notas.csv', 'r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo)

            for linha in leitor:
                if linha and linha[0] != 'numero':
                    print(f'Numero: {linha[0]}, Nome: {linha[1]}, Nota 1: {linha[2]}, Nota 2: {linha[3]}')

                    media = (float(linha[2]) + float(linha[3])) / 2
                    print(f'Média: {media:.2f}')

    case _:
        print('Saindo...')