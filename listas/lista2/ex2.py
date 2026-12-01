
# return:
#   lista c/ titulos dos filmes c/ genero alvo E possuem nota >= a de corte ----> Interestelar, Matrix, A origem 
#   tupla: (titulo, ano_lançamento) do mais antigo -----> Matrix, 1999

def verificar(filmes, genero_alvo, nota_corte):
    lista = []
    anolan_antigo = None
    titulo = None

    for filme in filmes:
        if filme[2] == genero_alvo and filme[3] >= nota_corte:
            lista.append(filme[0])

            if anolan_antigo is None or filme[1] < anolan_antigo:
                anolan_antigo = filme[1]
                titulo = filme[0]
            


    return (titulo, anolan_antigo), lista

def main():
    filmes = [
    ("Interestelar", 2014, "Ficção", 9.0),
    ("Matrix", 1999, "Ficção", 8.7),
    ("Titanic", 1997, "Romance", 7.8),
    ("Avatar", 2009, "Ficção", 7.5),
    ("A Origem", 2010, "Ficção", 8.8),
    ("Diário de uma Paixão", 2004, "Romance", 7.9)
]

    genero_alvo = "Ficção"
    nota_corte = 8.0

    resultado = verificar(filmes, genero_alvo, nota_corte)
    print(f'{resultado}')

main()