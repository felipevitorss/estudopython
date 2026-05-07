import random #importa a biblioteca ramdom (aleatória)
from time import sleep #importa a biblioteca time
print('-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--')
print('VOU PENSAR EM UM NÚMERO ENTRE 0 E 5. TENTE ADVINHAR!')
print('-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--')
numero = int(input('Em que número pensei? ')) #recebe um valor inteiro
print('PROCESSANDO...')
sleep(2) #função de esperar (2 segundos)
computador = random.randint(0,5) #computador irá escolher um número alatorio entre 0 e 5
if numero == computador: #caso o seu número digitado seja igual ao escolhido pelo computador
    print('PARABÉNS!, você acertou!') #mostra o resultado
else: #caso o número escolhido seja diferente do computador 
    print(f'GANHEI!. Eu pensei no número {computador} e não no {numero}') #mostra o resultado 