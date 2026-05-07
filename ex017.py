import math #importa a biblioteca matemática
co = float(input('Digite o cateto oposto: ')) #recebe um valor real
ca = float(input('Digite o cateto adjacente: ')) #recebe um valor real

resultado = math.hypot(ca,co) #calcula a hipotenusa do cateto oposto e o cateto adjacente
print('O comprimento da hipotenusa é {:.2f}'.format(resultado)) #mostra o resultado