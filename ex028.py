import random
from time import sleep
print('-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--')
print('VOU PENSAR EM UM NÚMERO ENTRE 0 E 5. TENTE ADVINHAR!')
print('-=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--=--')
numero = int(input('Em que número pensei? '))
print('PROCESSANDO...')
sleep(2)
computador = random.randint(0,5)
if numero == computador:
    print('PARABÉNS!, você acertou!')
else:
    print(f'GANHEI!. Eu pensei no número {computador} e não no {numero}')