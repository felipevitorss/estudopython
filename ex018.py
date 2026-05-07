import math
angulo = int(input('Digite o ângulo: '))
cos = math.cos(math.radians(angulo))
sen = math.sin(math.radians(angulo))
tan = math.tan(math.radians(angulo))
print('O ângulo {}° tem cosseno {:.2f}, seno {:.2f} e tangente {:.2f}'.format(angulo,cos,sen,tan))