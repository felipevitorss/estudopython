import math #importa a biblioteca matemática
angulo = int(input('Digite o ângulo: ')) #recebe um valor inteiro
cos = math.cos(math.radians(angulo)) #calcula o ângulo do coseno
sen = math.sin(math.radians(angulo)) #calcula o ângulo do seno
tan = math.tan(math.radians(angulo)) #calcula o ângulo da tangente
print('O ângulo {}° tem cosseno {:.2f}, seno {:.2f} e tangente {:.2f}'.format(angulo,cos,sen,tan)) #mostra o resultado