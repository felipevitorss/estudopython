from time import sleep
velocidade = float(input('Qual é a velocidade atual do carro? '))
print('VERIFICANDO...')
sleep(2)
if velocidade > 80:
    multa = (velocidade - 80) * 7
    print('MULTADO! Você excedeu o limite permitido que é de 80km/h')
    print('Você deve pagar a multa de R${:.2f}'.format(multa))
else:
    print('Tenha um bom dia! Diriga com segurança!')