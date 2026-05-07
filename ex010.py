real = float(input('Quanto você tem na carteira? R$')) #recebe um valor real

dolar = real/5.01 #converte o valor (em R$) recebido para dolar

print('Com R${} você pode comprar US${:.2f}'.format(real,dolar)) #mostra o resultado