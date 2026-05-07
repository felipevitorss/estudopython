km = float(input('Quantos km rodados? ')) #recebe um valor real
dias = int(input('Quantos dias rodados? ')) #recebe um valor inteiro

valor = (dias*60) + (km*0.15) #realiza o calculo do valor a ser pago
print('O total a pagar é de R${:.2f}'.format(valor)) #mostra na tela o resultado