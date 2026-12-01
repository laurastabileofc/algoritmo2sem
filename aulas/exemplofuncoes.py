def main():
    val1 = int(input("informe o valor 1 "))
    val2 = int(input("informe o valor 2 "))
                
    n = somar(val1, val2)
    print(n)

def somar(valor1, valor2):
    resultado = 3+ 5
    return resultado


main()





#Funções de String
#Funções da math








# def mostrar_disciplina(): #nome de função é sempre um verbo
#     print("Algoritmos")


# mostrar_disciplina() #para chamar a função basta 
#                     #colocar o seu nome e ()
# mostrar_disciplina()
# mostrar_disciplina()
# mostrar_disciplina()




# def mostrar_disciplina(nome_disciplina, curso): #recebendo argumentos/parâmetros
#     print(f"Disciplina , {nome_disciplina}! Do curso {curso}.")

# mostrar_disciplina("Banco de dados", "TADS")

# disciplina = input("Informe a disciplina")
# mostrar_disciplina(disciplina, "TADS")




# def somar(): #valor1, valor2, resultado só existem dentro da função
#     #são variáveis locais 
#     valor1 = int(input("Informe o primeiro valor"))
#     valor2 = int(input("Informe o segundo valor"))
#     resultado = valor1 + valor2
#     print(resultado)

# somar() 


# def somar(): #valor1, valor2, resultado só existem dentro da função
#     #são variáveis locais 
#     valor1 = int(input("Informe o primeiro valor"))
#     valor2 = int(input("Informe o segundo valor"))
#     resultado = valor1 + valor2
#     print(resultado)

# somar() 





# valor1 = input("Informe o primeiro valor")
# valor2 = input("Informe o segundo valor")

# def somar(val1, val2): #val1 e val2 só existem dentro da função
#     resultado = val1 + val2 #variável local 
#     mostrar_resultado(resultado)

# def mostrar_resultado(resul):
#     print(resul) #variável local 


# somar(int(valor1), int(valor2))
# print("Acabou")






# def realizar_prova(tentativas=20, tempo=60): #defino um valor padrão
#     print(f"Foram: {tentativas} tentativas no tempo de {tempo} minutos.")

# realizar_prova()  #não passei parâmetro        
# realizar_prova(2) #         
# realizar_prova(5, 120)      




# def calcular_dobro(n):
#     resul = n * 2
#     return  resul #return devolve algo pra quem chamar a função

# def calcular_dobro(n:int) -> int :
#     return n * 2

# resultado = calcular_dobro(7)
# print(f"O dobro é: {resultado}")




# def calcular_dobro(n:int) -> int :
#     return n * 2



#parei Turma A e Turma B
#daqui pra baixo não


#pulei esse
# def estatisticas_basicas(valores): #tupla
#     menor = min(valores)
#     maior = max(valores)
#     return menor, maior


# minimo, maximo = estatisticas_basicas([4, 1, 7, 20])
# print(f"O mínimo é: {minimo}, O máximo é: {maximo}")




# Variável local





#*
# def listar_algoritmos(*algoritmos):

#     print(f"Tipo do objeto: {type(algoritmos)}")
#     print(len(algoritmos)) 
#     for alg in algoritmos:
#         print(f"- {alg}")

# listar_algoritmos("Quick Sort", "Merge Sort", "Bubble Sort", "Heapsort")






# def imprimir_boletim(**notas):
#     for estudante, nota in notas.items():
#         print(f"Estudante: {estudante} - Nota: {nota}")

# imprimir_boletim(Aline=7.5, José=8.0, Júnior=6.4)






# def fatorial(n):
#     if n == 1: 
#         return 1
#     return n * fatorial(n - 1) 

# print(fatorial(5))






# Se você misturar diferentes tipos de parâmetros, o Python exige esta sequência exata:

# Posicionais/Obrigatórios: def func(a, b, ...)

# Variáveis Posicionais (*args): def func(a, *args)

# Nomeados com Valor Padrão (Opcionais): def func(a, *args, c=10)

# Variáveis Nomeadas (**kwargs): def func(a, *args, c=10, **kwargs)

#import math









# Faça um procedimento que recebe por parâmetro os valores necessários para o
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular.

#x = b**2 - 4 a c 
#-b +- sqrt(x) / 2 a 
# import math

# def calcular(a, b, c):
#     #calcular a fórmula
#     delta = (b**2) - (4*a*c)
#     resultado = math.sqrt(delta) / 2*a



# a = float(input("Informe o valor de A"))
# b = float(input("Informe o valor de B"))
# c = float(input("Informe o valor de C"))

# calcular(a, b, c)


# # 1 + 2 + 3 6
# 6 
# 5 4 3 2 1

# def verificar(numero):
#     n = numero
#     soma = 0

#     while n > 0:
#         n -= 1
#         if numero%n == 0:
#             soma += n
#         6        6
#     if soma == numero:
#         return 1
#     else:
#         return 0


# numero = float(input("Informe o número"))
# resultado = verificar(numero)








