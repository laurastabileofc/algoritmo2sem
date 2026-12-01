# armazenar o nome e quatro notas
# menu:
#   add aluno (nome + 4 notas)
#   remover aluno
#   média de cada aluno
#   nome do aluno com maior media
#   exibir todos os aluno: nome, notas e média
#   sair

alunos = {}

def cadastrar_alunos(alunos):
    while True:
        print('1 - Cadastrar aluno')
        print('2 - Remover aluno')
        print('3 - Calcular média de cada aluno')
        print('4 - Encontrar aluno com maior média')
        print('5 - Exibir todos os alunos')
        print('6 - Sair')

        opcao = int(input('Digite uma opção: '))

        match opcao:
            case 1:
                nome_aluno = str(input('Digite o nome do aluno: '))
                notas = []
                for i in range(4):
                    nota_aluno = float(input(f'Digite a {i + 1}° nota: '))
                    notas.append(nota_aluno)
                alunos[nome_aluno] = notas
                print(f'{alunos}')

            case 2:
                nome_aluno = str(input('Digite o nome do aluno que deseja remover: '))
                if nome_aluno in alunos:
                    alunos.pop(nome_aluno)
                    print(f'Exclusão concluída')
                    print(f'{alunos}')
                else:
                    print(f'Aluno inexistente')

            case 3: 
                for nome, notas in alunos.items():
                    media = sum(notas) / len(notas)
                    print(f'{nome}: média {media:.2f}')
            
            case 4:
                maior_media = None
                melhor_aluno = None
                for nome, notas in alunos.items():
                    media = sum(notas) / len(notas)

                    if maior_media is None or media > maior_media:
                        maior_media = media
                        melhor_aluno = nome
                if melhor_aluno is not None:
                    print(f'Aluno com maior média: {melhor_aluno}')
                    print(f'Média: {maior_media}')
                else:
                    print(f'Nenhum aluno cadastrado.')

            case 5:
                for nome, notas in alunos.items():
                    media = sum(notas) / len(notas)
                    print(f'Nome: {nome}')
                    print(f'Notas: {notas}')
                    print(f'Média: {media}')


            
            case 6:
                print(f'Saindo...')
                break

cadastrar_alunos(alunos)