print('-=' * 15)
print('ANALISADOR DE TRIÂNGULOS')
print('-=' * 15)
n1 = float(input('Primeiro segmento: ')) #recebe um valor real
n2 = float(input('Segmento segmento: ')) #recebe um valor real
n3 = float(input('Terceiro segmento: ')) #recebe um valor real
if n1 + n2 > n3 and n1 + n3 > n2 and n2 + n3 > n1: #calcula a possibilidade de formar um triangulo
    print('Os segmentos PODEM FORMAR um triângulo') #mostra o resultado
else: #caso o calculo não corresponda ao primeiro if
    print('Os segmentos NÃO PODEM FORMAR um triângulo') #mostra o resultado