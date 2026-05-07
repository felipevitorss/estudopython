import random
from time import sleep

itens = ('Pedra', 'Papel', 'Tesoura') #guarda as strings numa lista
computador = random.randint(0,2) #computador irá escolher um valor entre 0 e 2
print('''Suas opções:
[ 0 ] Pedra
[ 1 ] Papel
[ 2 ] Tesoura''') #menu de opções

jogador = int(input('Qual a sua jogada? ')) #recebe um valor inteiro

print('JO')
sleep(1) #função de esperar
print('KEN')
sleep(1) #função de esperar
print('PÔ!!!')
sleep(1) #função de esperar

print('-='*12)
print(f'Computador jogou \033[33m{itens[computador]}\033[m') #mostra o resultado do computador
print(f'Jogador jogou \033[34m{itens[jogador]}\033[m') #mostra o resultado do jogador
print('-='*12)

if computador == 0: #caso a escolha do computador seja 0
    if jogador == 0: #caso valor digitado seja 0
        print('EMPATE!') #mostra o resultado
    elif jogador == 1: #caso valor digitado seja 1 
        print('JOGADOR VENCEU!') #mostra o resultado
    elif jogador == 2: #caso valor digitado seja 2
        print('COMPUTADOR VENCEU!') #mostra o resultado
    else: #caso o valor não esteja entre 0 e 2
        print('Jogada inválida!!') #mostra o resultado
elif computador == 1: #caso a escolha do computador seja 1
    if jogador == 0: #caso valor digitado seja 0
        print('COMPUTADOR VENCEU!') #mostra o resultado
    elif jogador == 1: #caso valor digitado seja 1 
        print('EMPATE!') #mostra o resultado
    elif jogador == 2: #caso valor digitado seja 2
        print('JOGADOR VENCEU!') #mostra o resultado
    else: #caso o valor não esteja entre 0 e 2
        print('Jogada inválida!!') #mostra o resultado
elif computador == 2: #caso a escolha do computador seja 2
    if jogador == 0: #caso valor digitado seja 0
        print('JOGADOR VENCEU!') #mostra o resultado
    elif jogador == 1: #caso valor digitado seja 1 
        print('COMPUTADOR VENCEU!') #mostra o resultado
    elif jogador == 2: #caso valor digitado seja 2
        print('EMPATE!') #mostra o resultado
    else: #caso o valor não esteja entre 0 e 2
        print('Jogada inválida!!') #mostra o resultado