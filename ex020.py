import random #importa a biblioteca random (aleatório)
n1 = input('Primeiro aluno: ') #recebe o nome do primeiro aluno
n2 = input('Segundo aluno: ') #recebe o nome do primeiro segundo
n3 = input('Terceiro aluno: ') #recebe o nome do primeiro terceiro
n4 = input('Quarto aluno: ') #recebe o nome do primeiro qaurto
lista = [n1,n2,n3,n4] #coloca numa lista os nomes recebidos
random.shuffle(lista) #embaralha os nomes recebidos
print('A ordem de apresentação será') #mostra na tela o resultado 
print(lista) #mostra na tela o resultado 