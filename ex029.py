from time import sleep #importa a biblioteca time
velocidade = float(input('Qual é a velocidade atual do carro? ')) #recebe um valor real
print('VERIFICANDO...')
sleep(2) #função de esperar (2 segundos)
if velocidade > 80: #caso valor seja maior que 80
    multa = (velocidade - 80) * 7 #calculo da multa
    print('MULTADO! Você excedeu o limite permitido que é de 80km/h') #mostra o resultado
    print('Você deve pagar a multa de R${:.2f}'.format(multa)) #mostra o resultado
else: #caso o valor digitado seja <= 80
    print('Tenha um bom dia! Diriga com segurança!') #mostra o resultado