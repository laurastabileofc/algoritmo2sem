# ex 1 - fatorial
# n = 6
# def fatorial(n):
#     if n == 1:
#         return 1
#     return n * fatorial(n-1)

# resultado = fatorial(n)
# print(f'{resultado}')


# ex montar pasta
# from pathlib import Path

# pasta = Path('teste_revisao')
# pasta.mkdir(exist_ok=True)

# arquivo = pasta / 'dados.csv'
# arquivo.touch()
# print('Pasta e arquivos criados')

# 3 - json
# import json

# aluno = {
#     'nome': 'Ana',
#     'idade': 17,
#     'curso': 'ADS'
# }

# # Salvando
# with open('aluno.json', 'w', encoding='utf-8') as arquivo:
#     json.dump(aluno, arquivo, indent=4, ensure_ascii=False)

# # Lendo
# with open('aluno.json', 'r', encoding='utf-8') as arquivo:
#     dados = json.load(arquivo)

# print(dados)

# 4 - pandas
# import pandas as pd 

# df = pd.DataFrame({
#     'Nome': ['Ana', 'João'],
#     'Nota': [8, 10]
# })

# with pd.ExcelWriter('alunos.xlsx') as escritor:
#     df.to_excel(escritor, sheet_name='Alunos', index=False)

# print(f'Arquivo criado')