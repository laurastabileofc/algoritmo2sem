import pandas as pd

dados = {
    'Topico' :[
        '1 - introducao',
        '2 - estutura de dados', 
        '3 - leitura de arquivos',
        '4 - manipulacao de dados',
        '5 - analise de dados',
        '6 - tratamento de dados',
        '7 - exportacao',
        '8 - conclusao'
    ],

    'Explicacao':[
        'Pandas e uma biblioteca utilizada para leitura, manipulacao e analise, que organiza os dados em DataFrames.',

        'Sua estrutura em DataFrames e organizada em linhas e colunas, armazenada na memoria RAM',

        'Pandas permite ler arquivos CSV, Excel, JSON, Parquet e bancos de dados SQL',

        'E possivel filtrar dados, transformar valores e realizar operacoes sobre as colunas de um DataFrame',

        'O processamento por blocos permite analisar arquivos grandes sem carregar todos os dados na memoria ao mesmo tempo',

        'Pandas permite identificar valores ausentes e tratar linhas inconsistentes durante a leitura dos arquivos',

        'Os dados podem ser exportados para diferentes formatos, como CSV, Excel, JSON e Parquet',

        'Pandas facilita a organizacao, manipulacao e analise de dados, inclusive em arquivos grandes'
    ],


    'Exemplos':[
        'import pandas as pd',

        "df = pd.DataFrame({'Nome': ['Ana', 'Joao']})",

        'df = pd.read_csv("dados.csv")\n'
        'df = pd.read_excel("dados.xlsx")',

        'df_filtrado = df[df["Valor"]>0]',

        'for chunk in pd.read_csv("dados.csv", chunksize=1000):\n'
        'print(chunk)',

        'for chunk in pd.read_csv("dados.csv", chunksize=1000):\n'
        'print(chunk)',

        'df.to_csv("dados.csv", index=False)',

        'df.info(memory_usage="deep")'

    ]
}

# criando o dataframe
relatorio = pd.DataFrame(dados)

relatorio.to_csv('arquivos/relatorio_pandas.csv', index=False, encoding='utf-8')

print('Relatório criado com sucesso')