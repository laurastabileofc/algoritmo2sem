# ex 1
# Uma empresa monitora o consumo de energia de seus equipamentos. Cada registro contém:

# (identificador, horas_utilizadas, consumo_por_hora)

# Desenvolva uma função chamada analisar_consumo(registros, limite) que:
# 1. Calcule o consumo total de cada equipamento multiplicando as horas utilizadas pelo consumo por hora. OK
# 2. Identifique os equipamentos cujo consumo total ultrapassou o limite informado. ok
# 3. Calcule o consumo total de todos os equipamentos. ok
# 4. Identifique o equipamento com o maior consumo total.
# A função deverá retornar:
#  uma lista com os identificadores dos equipamentos acima do limite
# o consumo geral 
# e uma tupla contendo o identificador e o consumo do equipamento que mais consumiu energia.

# registros = [
#     (0, 3, 2),
#     (1, 10, 5), #50
#     (2, 1, 3),
#     (3, 5, 5) #25
# ]
# limite = 20

# def analisar_consumo(registros, limite):
#     consumo_geral = []
#     ultrapassou_limite = []
#     maior_consumo = None
#     id_maior = None

#     for registro in registros:
#         consumo = registro[1] * registro[2]
#         if consumo>limite:
#             ultrapassou_limite.append(registro[0])
#         consumo_geral.append(consumo)
#         if maior_consumo is None or consumo>maior_consumo:
#             maior_consumo = consumo
#             id_maior = registro[0]
#         consumo_total = sum(consumo_geral)

#     return ultrapassou_limite, consumo_total, (id_maior, maior_consumo)

# ultrapassou_limite, consumo_total, (id_maior, maior_consumo) = analisar_consumo(registros, limite)
# print(f'Ids que ultrapassaram o limite: {ultrapassou_limite}')
# print(f'Consumo geral: {consumo_total}')
# print(f'Identificador que consumiu mais energia: {id_maior,maior_consumo}')


# ----------------------------------------------------
# ex 2
# Uma biblioteca mantém uma lista de livros. Cada livro é representado por uma tupla:

# (titulo, ano_publicacao, categoria, quantidade_disponivel)

# Crie uma função chamada consultar_livros(livros, categoria) que:
# 1. Identifique os livros da categoria solicitada que possuem pelo menos uma unidade disponível.ok
# 2. Armazene os títulos desses livros em uma lista. ok
# 3. Identifique, entre os livros disponíveis dessa categoria, qual possui o ano de publicação mais recente.
# 4. Retorne:
#  a lista de títulos aprovados
# uma tupla contendo o título e o ano do livro mais recente.

# livros = [
#     ('livro1', 2000, 'romance', 3),
#     ('livro2', 2016, 'comédia', 2),
#     ('livro3', 1980, 'romance', 0),
#     ('livro4', 2020, 'suspense', 3),
#     ('livro5', 2003, 'romance', 2)
# ]

# categoria = 'romance'

# def consultar_livros(livros, categoria):
#     livros_aprovados = []
#     livro_recente = None
#     ano_recente = None

#     for livro in livros:
#         if livro[2] == categoria and livro[3]>0:
#             livros_aprovados.append(livro[0])
#             if ano_recente is None or livro[1]>ano_recente:
#                 livro_recente = livro[0]
#                 ano_recente = livro[1]

#     return livros_aprovados, (livro_recente, ano_recente)

# resultado = consultar_livros(livros, categoria)
# print(f'{resultado}')


# ------------------------------------------
# ex 3
# Uma empresa deseja desenvolver um sistema simples para controlar os funcionários e suas horas trabalhadas.

# Utilize um dicionário em que:
# - A chave seja o nome do funcionário.
# - O valor seja uma lista contendo as horas trabalhadas em cinco dias.
# Requisitos:
# 1. Utilize while e match/case.
# 2. No cadastro, solicite o nome e as horas trabalhadas em cinco dias.
# 3. Na atualização, solicite o nome do funcionário, o número do dia (1 a 5) e a nova quantidade de horas. Altere apenas o dia escolhido.
# 4. Antes de atualizar ou remover um funcionário, verifique se ele existe.
# 5. Calcule o total de horas utilizando os valores armazenados no dicionário.
# 6. Identifique o funcionário com maior total de horas.
# 7. O menu deve permanecer ativo até o usuário escolher sair.

# funcionarios = {
#     'Laura': [2, 3, 2, 5, 8],
#     'Sofia': [4, 2, 6, 4, 3]
# }

# def controlar_funcionarios(funcionarios):
#     while True:
#         print('1 - Cadastrar funcionário e horas trabalhadas')
#         print('2 - Atualizar horas de um dia')
#         print('3 - Remover funcionário')
#         print('4 - Calcular total de horas de cada funcionário')
#         print('5 - Identificar funcionário com maior total de horas')
#         print('6 - Listar todos os funcionários e suas horas')
#         print('7 - Sair')

#         opcao = int(input('Escolha sua opção: '))

#         match opcao:
#             case 1:
#                 nome_funcionario = str(input('Digite o nome do funcionário: '))
#                 horas = []
#                 for i in range(5):
#                     hora_funcionario = int(input(f'Digite a {i + 1}° hora: '))
#                     horas.append(hora_funcionario)
#                 funcionarios[nome_funcionario] = horas
#                 print(funcionarios)
            
#             case 2:
#                 func_atualizar = str(input('De qual funcionário deseja alterar a hora? '))
#                 if func_atualizar in funcionarios:
#                     dia_atualizar = int(input('Escolha o dia a se atualizar: '))
#                     hora_atualizar = float(input('Digite a nova hora: '))
#                     funcionarios[func_atualizar][dia_atualizar-1] = hora_atualizar
#                     print(f'{funcionarios}')
#                 else: 
#                     print(f'Funcionário inexistente.')

#             case 3:
#                 func_remover = str(input('Qual funcionário deseja remover: '))
#                 if func_remover in funcionarios:
#                     funcionarios.pop(func_remover)
#                     print(f'{funcionarios}')
#                 else: 
#                     print(f'Funcionário inexistente.')

#             case 4:
#                 for nome, horas in funcionarios.items():
#                     soma = sum(horas)
#                     print(f'{nome}: horas trabalhadas: {soma}')

#             case 5:
#                 mais_horas = None
#                 nome_mais = None
#                 for nome, horas in funcionarios.items():
#                     soma = sum(horas)

#                     if mais_horas is None or soma>mais_horas:
#                         mais_horas = soma
#                         nome_mais = nome
#                  print(f'Funcionário com mais horas trabalhadas: {nome}')

#             case 6:
#                 for nome, horas in funcionarios.items():
#                     print(f'Nome: {nome} horas: {horas}, total: {sum(horas)}')

#             case 7:
#                 print('Saindo...')
#                 break

# controlar_funcionarios(funcionarios)


# ---------------------------------------------
# ex 4
# Uma sala de cinema possui quatro fileiras com cinco assentos cada. (matriz 4x5)

# Os assentos são representados por uma matriz, em que:
# - 0 significa assento livre.
# - 1 significa assento ocupado.

# Crie uma função chamada analisar_assentos(assentos) que:
# 1. Exiba a matriz de assentos, mantendo o formato de linhas e colunas.ok
# 2. Calcule a quantidade total de assentos livres.ok
# 3. Identifique qual fileira possui a maior quantidade de assentos livres. ??
# 4. Construa uma nova matriz em que os valores sejam invertidos: 0 passa a ser 1 e 1 passa a ser 0. ??
# 5. Exiba a nova matriz.
# Restrições:
# - Não utilize NumPy.
# - Utilize laços de repetição.
# - A numeração das fileiras apresentada ao usuário deve começar em 1.
# - Em caso de empate na quantidade de assentos livres, considere a primeira fileira encontrada.

assentos = [
    [1, 0, 0, 0, 1],
    [1, 1, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 1, 0]
]

def analisar_assentos(assentos):
    assentos_vazios = 0
    nova_matriz = []

    maior_livres = None
    melhor_fileira = None

    print(f'Assentos:')
    for linha in assentos:
        print(*linha)

    for linha in assentos:
        for assento in linha:
            if assento == 0:
                assentos_vazios += 1
    print(f'Assentos vazios: {assentos_vazios}')

    for i in range(len(assentos)):
        livres_linha = 0

        for assento in assentos[i]:
            if assento == 0:
                livres_linha += 1

        if maior_livres is None or livres_linha>maior_livres:
            maior_livres = livres_linha
            melhor_fileira = i+1
    print(f'Fileira com mais assentos livres: {melhor_fileira}, quantidade: {maior_livres}')

    for linha in assentos:
        nova_linha = []

        for assento in linha:
            if assento == 0:
                nova_linha.append(1)
            else:
                nova_linha.append(0)
        nova_matriz.append(nova_linha)

    print('Nova matriz: ')
    for linha in nova_matriz:
        print(*linha)

analisar_assentos(assentos)


# --------------------
# ex 5

# Uma fábrica registra a quantidade de peças produzidas por três máquinas durante quatro dias.
# Cada linha representa uma máquina e cada coluna representa um dia.
# Desenvolva uma função chamada analisar_producao(producao) que:
# 1. Calcule o total de peças produzidas por cada máquina.ok
# 2. Calcule a média de produção de cada dia, considerando as três máquinas.ok
# 3. Identifique qual máquina produziu a maior quantidade total de peças.ok
# 4. Substitua todos os valores inferiores a 50 por 50.
# 5. Exclua a primeira linha da matriz modificada.
# 6. Reorganize a matriz resultante em um array de formato 4×2, utilizando reshape().

# Restrições:
# - Utilize NumPy.
# - Não utilize laços para os cálculos.
# - Calcule os totais e as médias antes de modificar a matriz.
# - Considere as máquinas numeradas a partir de 1.
# import numpy as np 

# producao = np.array([
#     [4, 2, 6, 7], #19
#     [3, 8, 12, 4], #27
#     [20, 3, 2, 15] #40
# ])

# def analisar_producao(producao):
#     soma_maquinas = np.sum(producao, axis=1)
#     print(f'{soma_maquinas}')

#     media_dias = np.mean(producao, axis=0)
#     print(f'{media_dias}')

#     indice_maior = np.argmax(soma_maquinas)
#     print(f'Máquina com maior produção: {indice_maior+1}')

#     producao[producao<50]=50
#     print(f'Produção atualizada: \n {producao}')

#     nova = np.delete(producao, 0, axis=0)
#     print(f'Primeira linha excluida: \n {nova}')

#     nova = nova.reshape(4, 2)
#     print(f'4x2: \n {nova}')

# analisar_producao(producao)