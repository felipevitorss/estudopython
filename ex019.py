import random #importa a biblioteca random (aleatório)
n1 = input('Primeiro aluno: ') #recebe o nome do primeiro aluno
n2 = input('Segundo aluno: ') #recebe o nome do primeiro segundo
n3 = input('Terceiro aluno: ') #recebe o nome do primeiro terceiro
n4 = input('Quarto aluno: ') #recebe o nome do primeiro quarto
lista = [n1,n2,n3,n4] #coloca numa lista os nomes recebidos
escolhido = random.choice(lista) #escolhe um dos quatro alunos aleatóriamente
print(f'O aluno escolhido foi {escolhido}') #mostra o resultado