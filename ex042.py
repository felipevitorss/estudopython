print('-=' * 15)
print('ANALISADOR DE TRIÂNGULOS')
print('-=' * 15)
n1 = float(input('Primeiro segmento: '))
n2 = float(input('Segmento segmento: '))
n3 = float(input('Terceiro segmento: '))
if n1 + n2 > n3 and n1 + n3 > n2 and n2 + n3 > n1:
    print('Os segmentos PODEM FORMAR um triângulo')
    if n1 == n2 == n3:
        print('O triângulo formado é EQUILÁTERO!')
    elif n1 == n2 and n1 != n3 or n2 == n3 and n1 != n2 or n1 == n3 and n2 != n3:
        print('O triângulo formado é ISÓSCELES!')
    elif n1 != n2 or n1 != n3 or n2 != n3:
        print('O triângulo formado é ESCALENO!')
else:
    print('Os segmentos NÃO PODEM FORMAR um triângulo')
