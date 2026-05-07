from time import sleep
print('-='*20)
print('CALCULADORA DE ÍNDICE DE MASSA CORPORAL')
print('-='*20)
peso = float(input('Qual o seu peso? '))
altura = float(input('Qual a sua altura? '))

imc = peso / (altura*altura)

print('CALCULANDO...')
sleep(2)
if imc < 18.5:
    print('O seu IMC é {:.2f}, você está abaixo de peso ideal!!'.format(imc))
elif imc >= 18.5 and imc <= 25:
    print('O seu IMC é {:.2f}, você está no peso ideal!!'.format(imc))
elif imc > 25 and imc <= 30:
    print('O seu IMC é {:.2f}, você está com sobrepeso!!'.format(imc))
elif imc > 30 and imc <= 40:
    print('O seu IMC é {:.2f}, você está obeso!!'.format(imc))
else:
    imc > 40
    print('O seu IMC é {:.2f}, você está com obesidade morbida!!'.format(imc))