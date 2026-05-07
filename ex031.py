viagem = float(input('Qual a distância da sua viagem? ')) #recebe um valor real
print(f'Você está prestes a começar uma viagem de {viagem}km') #mostra o resultado
if viagem > 200: #caso o valor seja maior que 200
    preco = viagem * 0.45 #multiplica o valor por 0.45
    print('E o preço da sua passagem será de R${:.2f}'.format(preco)) #mostra o resultado
else: #caso o valor seja menor ou igual a 200
    preco = viagem * 0.50 #multiplica o valor por 0.50
    print('E o preço da sua passagem será de R${:.2f}'.format(preco)) #mostra o resultado