km = float(input('Quantos km rodados? '))
dias = int(input('Quantos dias rodados? '))

valor = (dias*60) + (km*0.15)
print('O total a pagar é de R${:.2f}'.format(valor))