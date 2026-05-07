real = float(input('Quanto você tem na carteira? R$'))

dolar = real/5.01

print('Com R${} você pode comprar US${:.2f}'.format(real,dolar))