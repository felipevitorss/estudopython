print('-=' * 15)
print('ANALISADOR DE TRIÂNGULOS')
print('-=' * 15)
n1 = float(input('Primeiro segmento: ')) #recebe um valor real
n2 = float(input('Segmento segmento: ')) #recebe um valor real
n3 = float(input('Terceiro segmento: ')) #recebe um valor real
if n1 + n2 > n3 and n1 + n3 > n2 and n2 + n3 > n1: #calcula a soma de dois valores e que sejam maiores que o terceiro valor
    print('Os segmentos PODEM FORMAR um triângulo') #mostra o resultado
    if n1 == n2 == n3: #caso os três valores sejam igual
        print('O triângulo formado é EQUILÁTERO!') #mostra o resultado
    elif n1 == n2 and n1 != n3 or n2 == n3 and n1 != n2 or n1 == n3 and n2 != n3: #calcula se dois valores são iguais e um diferente
        print('O triângulo formado é ISÓSCELES!') #mostra o resultado
    elif n1 != n2 or n1 != n3 or n2 != n3: #calcula se todos os valores são diferentes
        print('O triângulo formado é ESCALENO!') #mostra o resultado
else: #caso o calculo não corresponda ao primeiro if
    print('Os segmentos NÃO PODEM FORMAR um triângulo') #mostra o resultado
