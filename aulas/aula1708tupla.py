# tupla
# dicionario
# ex de função
# ex de lista

# imutável
# numeros = (100, 50) #com [] é uma lista, com () é uma tupla
# numeros = '100', '50' #tambem é uma tupla
# print(numeros[0])  #(tupla[posição])
# print(numero[1])

# tupla1 = ('r') #sem a , ele seria tipo "str" 
# print(type(tupla1))

# tupla2 = ('r',) #com a , ele é um tupla
# print(type(tupla2))

# t = tuple('laura') #quebra a palavra em letras ('l', 'a', 'u'...)
# print(t)
# print(type(t))



# numeros = '100', '50'
# for i in numeros:
#     print(i)

# numeros = '300', '800' #os valores foram mudados pq recriamos ela, não é possivel mudar o valor existente de uma tupla
# for i in numeros:
#     print(i)


# if (0,1,2000) < (0,3,4): #ele compara o 1° numero, se for igual, ele compara o segundo e printa o resultado
#     print(True)
# else:
#     print(False)

# txt = 'algoritmos é a matéria mais fácil do curso'
# palavras = txt.split()
# lista = list()
# for palavra in palavras:
#     lista.append((len(palavra),palavra))

# # print(lista)

# lista.sort(reverse=True)
# res = list()
# for tamanho, palavra in lista:
#     res.append(palavra)
#     print(res)


# split:
# email = 'laurastabilecosta@gmail.com'
# nomeusuario, dominio = email.split('@') #o split vai separar a partir do @
# print(nomeusuario)
# print(dominio)

# exemplo = ('primeira', 'aula')
# (x,y) = exemplo
# print(x)
# print(y)


# inverter os valores
# x = 20
# y = 70
# print(f'valores originais: {x} e {y}')
# x , y = y , x
# print(f'valores invertidos: {x} e {y}')




