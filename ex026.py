frase = str(input('Digite uma frase: ')).upper().strip() #recebe uma string e corta os espaços antes e depois da palavra digitada 
print('A letra "a" aparece {} vezes na frase'.format(frase.count('A'))) #mostra o resultado de quantos 'A' tem na frase digitada
print('A letra "a" aparece pela primeira vez na posição {}'.format(frase.find('A')+1)) #mostra o resultado e também a posição do primeiro 'A'
print('A letra "a" aparece pela última veez na posição {}'.format(frase.rfind('A')+1)) #mostra o resultado e também a posição do último 'A'