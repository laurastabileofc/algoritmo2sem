# PATHLIB

# from pathlib import Path
# caminho = Path(caminho)

# mkdir - cria um diretorio
# exists - verifica se existe
# stat - obtem infos, como tamanho
# suffix - retorna a extensao
# stem - retorna nome sem extensão
# unlink - exclui um arquivo

# METODOS DE EXECUÇÃO
# try - tenta executar
# except - trata o erro
# else - executa se nao houver nenhum erro 
# finally - executa sempre

# JSON
# import json

# json.dump() - escreve dados python em um arquivo json
# json.dumps() - converte dados python em str json
# json.load() - le dados de um json
# json.loads() - converte de json p python

# CSV
# import csv

# csv.reader() - le linhas como listas
# csv.writer() - escreve linhas
    # writerow() - escreve 1 linha
    # writerows() - escreve várias linhas
# csv.DictReader() - le linhas como dicionarios
# csv.DictWriter() - escreve linhas usando dicionarios

# import csv

# with open('alunos.csv', 'r', encoding='utf-8') as arquivo:
#     leitor = csv.reader(arquivo)

#     for linha in leitor:
#         print(linha)

# PANDAS 
# manipulação em tabelas
# import pandas as pd

# DataFrame - estrutura tabular, linhas e colunas

# PANDAS - READ_CVS()
# df = pd.read_csv('vendas.csv')

# sep - define a separação das colunas
# encoding - codificação de caracteres
# usecols - quais colunas serao carregadas
# parse_dates - converte colunas p datas
# dtype - tipo de dado das colunas
# na_values - valores que devem ser interpretados como ausentes
# on_bad_lines - como lidar com linhas problematicas
# engine - mecanismo p leitura

# PANDAS - EXCEL
# ExcelWriter()

# with pd.ExcelWriter('relatorio.xlsx') as escritor:
#     df1.to_excel(escritor, sheet_name='Alunos', index=False)
#     df2.to_excel(escritor, sheet_name='Notas', index=False)

# MEMÓRIA E ARQUIVOS GRANDES

# chunksize - ler em partes
# memory_usage(deep=true) - qnt de memoria as colunas estao utilizando 
# astype('category') - define um valor como categoria, uado p arquivos com a mesma coisa repetida muitas vezes
# downcasting - tipos numericos menores se suficentes

# ETL - Extração, transformação e carregamento

# E: extract - obter dados
# T: transform - limpar, filtrar, organizar, modificar dados
# L: load - salvar os dados em outro arquivo