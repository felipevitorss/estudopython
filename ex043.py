from time import sleep #importa a biblioteca time
print('-='*20)
print('CALCULADORA DE ÍNDICE DE MASSA CORPORAL')
print('-='*20)
peso = float(input('Qual o seu peso? ')) #recebe um valor real
altura = float(input('Qual a sua altura? ')) #recebe um valor real

imc = peso / (altura*altura) #calcula o imc

print('CALCULANDO...')
sleep(2) #função de esperar
if imc < 18.5: #caso o imc seja menor que 18.5
    print('O seu IMC é {:.2f}, você está abaixo de peso ideal!!'.format(imc)) #mostra o resultado
elif imc >= 18.5 and imc <= 25: #caso o imc esteja entre 18.5 e 25
    print('O seu IMC é {:.2f}, você está no peso ideal!!'.format(imc)) #mostra o resultado
elif imc > 25 and imc <= 30: #caso o imc esteja entre 26 e 30
    print('O seu IMC é {:.2f}, você está com sobrepeso!!'.format(imc)) #mostra o resultado
elif imc > 30 and imc <= 40: #caso o imc esteja entre 31 e 40
    print('O seu IMC é {:.2f}, você está obeso!!'.format(imc)) #mostra o resultado
else:
    imc > 40 #caso o imc seja maior que 40
    print('O seu IMC é {:.2f}, você está com obesidade morbida!!'.format(imc)) #mostra o resultado